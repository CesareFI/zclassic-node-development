set -eu
d=$1
input=$2
hash=$(sha256sum "$input" | cut -d' ' -f1)
test "$hash" = 8a2f9fa95070fe2ea763309f0a52687cdb16ed582df90f5391c09a55e7290f0a
cc -std=c23 -O1 -g -Wall -Wextra -Werror -pedantic -fsanitize=address,undefined -fno-omit-frame-pointer -Iplatform/modules/slhdsa/include -Iplatform/modules/sha3/include -Iplatform/modules/base/include "$d/check.c" platform/modules/slhdsa/src/*.c platform/modules/sha3/src/sha3.c platform/modules/base/src/cleanse.c -o "$d/check"
ASAN_OPTIONS=detect_leaks=1 UBSAN_OPTIONS=halt_on_error=1 "$d/check" < "$input"
