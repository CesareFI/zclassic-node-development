set -eu
d=$1
cc -std=c23 -O1 -g -Wall -Wextra -Werror -pedantic -fsanitize=address,undefined -fno-omit-frame-pointer -Iplatform/modules/slhdsa/include -Iplatform/modules/sha3/include -Iplatform/modules/base/include "$d/check.c" platform/modules/slhdsa/src/*.c platform/modules/sha3/src/sha3.c platform/modules/base/src/cleanse.c -o "$d/check"
ASAN_OPTIONS=detect_leaks=1 UBSAN_OPTIONS=halt_on_error=1 "$d/check"
