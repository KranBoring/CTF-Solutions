package main

import (
	"bytes"
	"encoding/hex"
	"encoding/json"
	"fmt"
	"math/big"
	"os"
	"strings"

	"github.com/consensys/gnark-crypto/ecc"
	"github.com/consensys/gnark/backend"
	"github.com/consensys/gnark/backend/groth16"
	"github.com/consensys/gnark/constraint/solver"
	"github.com/consensys/gnark/frontend"
	"github.com/consensys/gnark/frontend/cs/r1cs"
	"github.com/consensys/gnark/std/algebra/emulated/sw_emulated"
	"github.com/consensys/gnark/std/math/emulated"
)

var fakeSlope *big.Int

// fakeSlopeRatioHint preserves gnark's ordinary chord-slope behavior and
// supplies mu only for the deliberate 0/0 ratio in the final GLV addition.
func fakeSlopeRatioHint(field *big.Int, inputs, outputs []*big.Int) error {
	return emulated.UnwrapHint(inputs, outputs, func(p *big.Int, in, out []*big.Int) error {
		if len(in) != 2 || len(out) != 1 {
			return fmt.Errorf("ratio hint: expected two inputs and one output")
		}
		numerator := new(big.Int).Mod(in[0], p)
		denominator := new(big.Int).Mod(in[1], p)
		if denominator.Sign() == 0 {
			if numerator.Sign() == 0 {
				if fakeSlope == nil {
					return fmt.Errorf("ratio hint: mu was not initialized")
				}
				out[0].Mod(fakeSlope, p)
			} else {
				// The circuit's ratio assertion will reject this case.
				out[0].SetInt64(0)
			}
			return nil
		}
		inverse := new(big.Int).ModInverse(denominator, p)
		if inverse == nil {
			return fmt.Errorf("ratio hint: denominator has no inverse")
		}
		out[0].Mul(numerator, inverse).Mod(out[0], p)
		return nil
	})
}

// forcedScalarDecomposition selects an equivalent short GLV representative
// for the one scalar used by this attack. All other calls use gnark's hint.
func forcedScalarDecomposition(original solver.Hint, targetS, s1Abs, s2Abs, lambda *big.Int) solver.Hint {
	return func(nativeMod *big.Int, inputs, outputs []*big.Int) error {
		matched := false
		err := emulated.UnwrapHintContext(nativeMod, inputs, outputs, func(hc emulated.HintContext) error {
			moduli := hc.EmulatedModuli()
			if len(moduli) != 1 {
				return fmt.Errorf("GLV decomposition: expected one emulated modulus")
			}
			_, nativeOutputs := hc.NativeInputsOutputs()
			emuInputs, emuOutputs := hc.InputsOutputs(moduli[0])
			if len(emuInputs) != 2 || len(emuOutputs) != 2 || len(nativeOutputs) != 2 {
				return fmt.Errorf("GLV decomposition: unexpected hint dimensions")
			}
			if emuInputs[0].Cmp(targetS) == 0 && emuInputs[1].Cmp(lambda) == 0 {
				// s = (2C-5) - 5*lambda (mod r), C=lambda+1.
				emuOutputs[0].Set(s1Abs)
				emuOutputs[1].Set(s2Abs)
				nativeOutputs[0].SetInt64(0)
				nativeOutputs[1].SetInt64(1)
				matched = true
			}
			return nil
		})
		if err != nil {
			return err
		}
		if matched {
			return nil
		}
		return original(nativeMod, inputs, outputs)
	}
}

func readHexFile(path string) ([]byte, error) {
	data, err := os.ReadFile(path)
	if err != nil {
		return nil, err
	}
	decoded, err := hex.DecodeString(strings.TrimSpace(string(data)))
	if err != nil {
		return nil, fmt.Errorf("decode %s: %w", path, err)
	}
	return decoded, nil
}

func proveLocally(sText, pxText, pyText, aText, bText, muText, pkPath, vkPath string) error {
	var fr emulated.BLS12381Fr
	var fp emulated.BLS12381Fp
	s, err := parseElement(sText, fr.Modulus(), true)
	if err != nil {
		return fmt.Errorf("s: %w", err)
	}
	if new(big.Int).Mod(s, big.NewInt(9)).Sign() == 0 {
		return fmt.Errorf("s must not be a multiple of 9")
	}
	parseFp := func(name, value string) (*big.Int, error) {
		n, e := parseElement(value, fp.Modulus(), false)
		if e != nil {
			return nil, fmt.Errorf("%s: %w", name, e)
		}
		return n, nil
	}
	px, err := parseFp("p_x", pxText)
	if err != nil {
		return err
	}
	py, err := parseFp("p_y", pyText)
	if err != nil {
		return err
	}
	a, err := parseFp("a", aText)
	if err != nil {
		return err
	}
	b, err := parseFp("b", bText)
	if err != nil {
		return err
	}
	fakeSlope, err = parseFp("mu", muText)
	if err != nil {
		return err
	}

	assignment := &ChallengeCircuit{
		S: emulated.ValueOf[emulated.BLS12381Fr](s),
		P: swPoint(px, py),
		A: swPoint(a, b),
	}
	ccs, err := frontend.Compile(ecc.BN254.ScalarField(), r1cs.NewBuilder, &ChallengeCircuit{})
	if err != nil {
		return fmt.Errorf("compile challenge circuit: %w", err)
	}
	fmt.Fprintf(os.Stderr, "compiled R1CS: %d constraints, %d public variables\n", ccs.GetNbConstraints(), ccs.GetNbPublicVariables())

	pkBytes, err := readHexFile(pkPath)
	if err != nil {
		return err
	}
	pk := groth16.NewProvingKey(ecc.BN254)
	pkReader := bytes.NewReader(pkBytes)
	if _, err := pk.ReadFrom(pkReader); err != nil {
		return fmt.Errorf("read proving key: %w", err)
	}
	if pkReader.Len() != 0 {
		return fmt.Errorf("proving key has %d trailing bytes", pkReader.Len())
	}

	fullWitness, err := frontend.NewWitness(assignment, ecc.BN254.ScalarField())
	if err != nil {
		return fmt.Errorf("build full witness: %w", err)
	}
	var ratioHint, decompositionHint solver.Hint
	for _, hint := range sw_emulated.GetHints() {
		hintName := solver.GetHintName(hint)
		if strings.HasSuffix(hintName, ".ratioHint") {
			ratioHint = hint
		}
		if strings.HasSuffix(hintName, ".decomposeScalarG1") {
			decompositionHint = hint
		}
	}
	if ratioHint == nil || decompositionHint == nil {
		return fmt.Errorf("could not locate gnark GLV decomposition/ratio hints")
	}
	lambda := sw_emulated.GetBLS12381Params().Eigenvalue
	cVal := new(big.Int).Add(lambda, big.NewInt(1))
	s1Abs := new(big.Int).Sub(new(big.Int).Mul(big.NewInt(2), cVal), big.NewInt(5))
	s2Abs := big.NewInt(5)
	targetS := new(big.Int).Sub(s1Abs, new(big.Int).Mul(s2Abs, lambda))
	targetS.Mod(targetS, fr.Modulus())
	proof, err := groth16.Prove(
		ccs,
		pk,
		fullWitness,
		backend.WithSolverOptions(
			solver.OverrideHint(solver.GetHintID(ratioHint), fakeSlopeRatioHint),
			solver.OverrideHint(
				solver.GetHintID(decompositionHint),
				forcedScalarDecomposition(decompositionHint, targetS, s1Abs, s2Abs, lambda),
			),
		),
	)
	if err != nil {
		return fmt.Errorf("prove: %w", err)
	}

	if vkPath != "" {
		vkBytes, err := readHexFile(vkPath)
		if err != nil {
			return err
		}
		vk := groth16.NewVerifyingKey(ecc.BN254)
		vkReader := bytes.NewReader(vkBytes)
		if _, err := vk.ReadFrom(vkReader); err != nil {
			return fmt.Errorf("read verifying key: %w", err)
		}
		if vkReader.Len() != 0 {
			return fmt.Errorf("verifying key has %d trailing bytes", vkReader.Len())
		}
		publicWitness, err := frontend.NewWitness(assignment, ecc.BN254.ScalarField(), frontend.PublicOnly())
		if err != nil {
			return fmt.Errorf("build public witness: %w", err)
		}
		if err := groth16.Verify(proof, vk, publicWitness); err != nil {
			return fmt.Errorf("local verification failed: %w", err)
		}
	}

	var proofBuffer bytes.Buffer
	if _, err := proof.WriteTo(&proofBuffer); err != nil {
		return fmt.Errorf("serialize proof: %w", err)
	}
	request := SubmitRequest{S: sText, PX: pxText, PY: pyText, ProofHex: hex.EncodeToString(proofBuffer.Bytes())}
	encoder := json.NewEncoder(os.Stdout)
	encoder.SetIndent("", "  ")
	return encoder.Encode(request)
}

func swPoint(x, y *big.Int) sw_emulated.AffinePoint[emulated.BLS12381Fp] {
	return sw_emulated.AffinePoint[emulated.BLS12381Fp]{
		X: emulated.ValueOf[emulated.BLS12381Fp](x),
		Y: emulated.ValueOf[emulated.BLS12381Fp](y),
	}
}
