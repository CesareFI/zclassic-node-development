/* Independent ACVP fixture driver. Its only inputs are named public NIST data. */
#define _POSIX_C_SOURCE 200809L
#include <inttypes.h>
#include <stdio.h>
#include <string.h>
#include <time.h>
#include <sys/resource.h>
#include "slhdsa/slhdsa.h"

struct field { uint8_t bytes[30000]; size_t n; };
static struct field seed, pk, sk, msg, ctx, sig;
static uint8_t result_sig[ZCL_SLHDSA_SHAKE_256S_SIGNATURE_SIZE], result_sk[128], result_pk[64];

static bool read_field(struct field *f)
{
    uint8_t head[2];
    if (fread(head, 1, 2, stdin) != 2) return false;
    f->n = (size_t)head[0] * 256 + head[1];
    return f->n <= sizeof(f->bytes) && fread(f->bytes, 1, f->n, stdin) == f->n;
}

struct random_input { size_t used; };
static bool random_bytes(void *arg, uint8_t *dest, size_t n)
{
    struct random_input *r = arg;
    if (n > seed.n - r->used) return false;
    memcpy(dest, seed.bytes + r->used, n);
    r->used += n;
    return true;
}

int main(int argc, char **argv)
{
    if (argc != 2 || !read_field(&seed) || !read_field(&pk) || !read_field(&sk) ||
        !read_field(&msg) || !read_field(&ctx) || !read_field(&sig) || getchar() != EOF) return 2;
    const enum zcl_slhdsa_param suite = ZCL_SLHDSA_SHAKE_256S;
    struct timespec begin, end;
    struct random_input r = {0};
    struct rusage usage;
    int status;
    bool match = true;
    if (clock_gettime(CLOCK_MONOTONIC, &begin)) return 2;
    if (!strcmp(argv[1], "keyGen")) {
        status = zcl_slhdsa_keygen(suite, random_bytes, &r, result_pk, sizeof result_pk, result_sk, sizeof result_sk);
        match = pk.n == sizeof result_pk && sk.n == sizeof result_sk && r.used == seed.n &&
            !memcmp(result_pk, pk.bytes, pk.n) && !memcmp(result_sk, sk.bytes, sk.n);
    } else if (!strcmp(argv[1], "det") || !strcmp(argv[1], "hedged")) {
        if (!strcmp(argv[1], "det"))
            status = zcl_slhdsa_sign_deterministic(suite, sk.bytes, sk.n, msg.bytes, msg.n, ctx.bytes, ctx.n, result_sig, sizeof result_sig);
        else
            status = zcl_slhdsa_sign(suite, sk.bytes, sk.n, msg.bytes, msg.n, ctx.bytes, ctx.n, random_bytes, &r, result_sig, sizeof result_sig);
        match = r.used == seed.n && sig.n == sizeof result_sig && !memcmp(result_sig, sig.bytes, sig.n);
    } else if (!strcmp(argv[1], "sigVer")) {
        status = zcl_slhdsa_verify(suite, pk.bytes, pk.n, msg.bytes, msg.n, ctx.bytes, ctx.n, sig.bytes, sig.n);
    } else return 2;
    if (clock_gettime(CLOCK_MONOTONIC, &end) || getrusage(RUSAGE_SELF,&usage)) return 2;
    int64_t ns = (int64_t)(end.tv_sec - begin.tv_sec) * 1000000000 + end.tv_nsec - begin.tv_nsec;
    printf("%d %d %" PRId64 " %ld\n", status, (int)match, ns, usage.ru_maxrss);
    return 0;
}
