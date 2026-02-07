import time
import sys

def prsong():
    song = [
        'Zhanyma kelshy',
        'Sagynamyn seny',
        'Cyigym keledy',
        'menen ketpeshy'
    ]
    delays = [1.4, 1.7, 1.7, 1.7]


    print('ketpe')
    time.sleep(1.2)


    for delay in range(3):
        print(' ')
        

        for i, l in enumerate(song):
            for ai in l:
                sys.stdout.write(ai)
                sys.stdout.flush()
                time.sleep(0.07)
            print(' ')
            time.sleep(delays[i])

    time.sleep(0.5)

if __name__ == '__main__':
    prsong()
