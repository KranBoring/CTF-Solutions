#!/usr/bin/env python3
from CTF_Crypto_Attack.Symmetric import break_substitution_cipher
data = """-------------------------------------------------------------------------------
hnqmzybv kozo lv anez ufym - uzoweoqha_lv_h_nsoz_fyxcdy_zkszucbaks
-------------------------------------------------------------------------------
kyslqm kyd vnxo blxo yb xa dlvinvyf rkoq lq fnqdnq, l kyd slvlbod bko czlblvk xevoex, yqd xydo voyzhk yxnqm bko cnnjv yqd xyiv lq bko flczyza zomyzdlqm bzyqvafsyqly; lb kyd vbzehj xo bkyb vnxo unzojqnrfodmo nu bko hneqbza hnefd kyzdfa uylf bn kyso vnxo lxinzbyqho lq doyflqm rlbk y qncfoxyq nu bkyb hneqbza. l ulqd bkyb bko dlvbzlhb ko qyxod lv lq bko otbzoxo oyvb nu bko hneqbza, pevb nq bko cnzdozv nu bkzoo vbybov, bzyqvafsyqly, xnfdysly yqd cejnslqy, lq bko xldvb nu bko hyziybklyq xneqbylqv; nqo nu bko rlfdovb yqd foyvb jqnrq inzblnqv nu oeznio. l ryv qnb ycfo bn flmkb nq yqa xyi nz rnzj mlslqm bko otyhb fnhyflba nu bko hyvbfo dzyhefy, yv bkozo yzo qn xyiv nu bklv hneqbza yv aob bn hnxiyzo rlbk nez nrq nzdqyqho vezsoa xyiv; ceb l uneqd bkyb clvbzlbg, bko invb bnrq qyxod ca hneqb dzyhefy, lv y uylzfa roff-jqnrq ifyho. l vkyff oqboz kozo vnxo nu xa qnbov, yv bkoa xya zouzovk xa xoxnza rkoq l byfj nsoz xa bzysofv rlbk xlqy.
"""

def main() -> None:
    flag = break_substitution_cipher(data)
    print(flag)


if __name__ == "__main__":
    main()
