#!/usr/bin/python3
import subprocess

def runCommand(command):
    print(command)
    result = subprocess.run(command, shell=True, stdout=subprocess.PIPE, text=True)
    for line in result.stdout.splitlines(keepends=True):
        print(line)

def updateConfig():
    filename = '/boot/config.txt'
    key = b'dtoverlay'
    value = b'i2c-rtc,pcf8563'
    fr = open(filename, 'rb')
    try:
        lines = fr.readlines()
        update = 0
        newValue = b''
        for line in lines :
            if line and line.count(key) > 0:
                if not line.strip().startswith(b'#'):
                    sps = line.split(b'=', 2)
                    if len(sps) == 2 and sps[1] == value:
                        update = 1
                    elif update == 0:
                        newValue += key + b'=' + value + b'\r\n'
                        update = 2
            else:
                newValue += line
        if not update == 1:
            if update == 0:
                newValue += b'\r\n' + key + b'=' + value
            fw = open(filename, 'wb')
            try:
                fw.write(newValue)
            finally:
                fw.close()
    finally:
        fr.close()

def removeFakeHwclock():
    command = 'sudo systemctl status fake-hwclock.service'
    result = subprocess.run(command, shell=True, stdout=subprocess.PIPE, text=True)
    info = result.stdout.splitlines(keepends=True)
    for line in info:
        if line and line.strip().startswith('Loaded:'):
            strps = line.split('fake-hwclock.service; ', 2)
            if len(strps) == 2 and strps[1].strip().startswith('enabled'):
                command = 'sudo systemctl disable fake-hwclock.service'
                runCommand(command)

def updateHwcloclSet() :
    filename = '/lib/udev/hwclock-set'
    fr = open(filename, 'rb')
    key = b'-e /run/systemd/system'
    update = False
    doUpdate = False
    try:
        lines = fr.readlines()
        newValue = b''
        for line in lines :
            if line and line.strip().startswith(b'if') and line.count(key):
                update = True
                doUpdate = True
            if update :
                newValue += b'#'
            if line and line.strip() == b'fi':
                update = False
            newValue += line
        if doUpdate :
            fw = open(filename, 'wb')
            try:
                fw.write(newValue)
            finally:
                fw.close()
    finally:
        fr.close()

if __name__ == "__main__":
    updateConfig()
    updateHwcloclSet()
    removeFakeHwclock()
