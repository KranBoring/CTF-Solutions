import numpy as np

out_stage_1 = np.load('output_stage1.npz')
out_stage_2 = np.load('output_stage2.npz')


def main():
    print(out_stage_1['flag'])
    print(out_stage_2)

if __name__ == '__main__':
    main()