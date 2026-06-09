import shutil
from os import path

if path.exists('test.txt'):
    src = path.realpath('test.txt')
    head,tail = path.split(src)
    print('path:'+head)
    print('file:'+tail)
    dst = src + '.bak'
    shutil.copy(src,dst)
    shutil.copystat(src,dst)


