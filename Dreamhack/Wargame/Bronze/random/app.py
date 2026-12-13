import sys
from NFSR import *

def chall():
    sys.stdout.flush()
    
    level = 1
    max = 5
    
    while level <= max:
        print(f"level {level}!")
        size = 16
        nfsr = NFSR(size)
        
        ol = 50 + level * 15
        obs = [nfsr.next() for _ in range(ol)]
        
        print(f"seq : {''.join(map(str, obs))}")
        print(f"size : {size} bit")
        print(f"tap : {len(nfsr.taps)}")
        sys.stdout.flush()
        
        ans = [nfsr.next() for _ in range(8)]
        
        print("\nanswer: ", end='')
        sys.stdout.flush()
        pred = input().strip()
            
        if len(pred) != 8 or not all(c in '01' for c in pred):
            print("nope!\n")
            sys.stdout.flush()
            return
            
        pred = [int(c) for c in pred]
            
        if pred == ans:
            print(f"Correct!\n")
            sys.stdout.flush()
            level += 1
        else:
            print(f"nope!")
            sys.stdout.flush()
            return
                
    print(f"Here is your flag! {flag}")
    sys.stdout.flush()

if __name__ == "__main__":
    chall()