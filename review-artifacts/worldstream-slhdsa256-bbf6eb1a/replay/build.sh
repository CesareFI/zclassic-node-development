set -eu
cc -std=c23 -O2 -Wall -Wextra -Werror -pedantic -Iplatform/modules/slhdsa/include -Iplatform/modules/sha3/include -Iplatform/modules/base/include "$1/replay.c" platform/modules/slhdsa/src/*.c platform/modules/sha3/src/sha3.c platform/modules/base/src/cleanse.c -o "$1/replay"
