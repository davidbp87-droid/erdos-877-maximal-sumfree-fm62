#!/bin/sh
set -e
cd "$(dirname "$0")"
gcc -O3 -march=native -o main main.c
nice -n 10 ./main 40 62 > results.txt
cat results.txt
python3 verify.py
