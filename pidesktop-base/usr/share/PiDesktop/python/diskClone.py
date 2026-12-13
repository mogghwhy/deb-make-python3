#!/usr/bin/python3
import subprocess
#from pppBoot import Manager;

def runCommand(command):
    print(command)
    result = subprocess.run(command, shell=True, stdout=subprocess.PIPE, text=True)
    print(result.stdout, end='')

def newPartition(sd):
    command = 'echo -e "o\nn\np\n1\n\n\nw\n" | sudo fdisk ' + sd
    subprocess.run(command, shell=True)

def chekSD():
    command = 'ls -la /dev/sd*'
    result = subprocess.run(command, shell=True, stdout=subprocess.PIPE, text=True)
    info = result.stdout.splitlines(keepends=True)
    if len(info) > 0:
        sd = ''
        num = 0
        for line in info :
            if line.startswith("ls:") :
                print('Please insert mSATA disk.')
                return
            if line.strip()[-1].isdigit():
                num += 1
            else:
                sd = line.strip('\r\n')
#        if num == 0:
#            newPartition(sd);
        diskClone();
    else:
        print('Please insert mSATA disk.')
 
def diskClone():
    message = "Calling the 'SD Card copier' to clone the filesystem from SD Card to SSD..."
    print(message)
    command = 'piclone'
    runCommand(command)
#    m = Manager();
#    m.runask();

if __name__ == "__main__":
    chekSD()
