#include "slhdsa/slhdsa.h"
#include <stdio.h>
#include <string.h>

enum { GUARD = 16, MARK = 0xa5 };
static uint8_t public_buf[GUARD * 2 + ZCL_SLHDSA_MAX_PUBLIC_KEY_SIZE];
static uint8_t secret_buf[GUARD * 2 + ZCL_SLHDSA_MAX_SECRET_KEY_SIZE];
static uint8_t sig_buf[GUARD * 2 + ZCL_SLHDSA_MAX_SIGNATURE_SIZE];

struct request { size_t len; unsigned calls; };

static bool partial_random(void *ctx, uint8_t *dst, size_t len)
{
    struct request *request = ctx;
    request->calls++;
    request->len = len;
    memset(dst, 0x3c, len / 2);
    return false;
}

static bool exact_wipe(const uint8_t *p, size_t capacity, size_t used)
{
    for (size_t i = 0; i < capacity; i++) {
        const uint8_t expected = i >= GUARD && i < GUARD + used ? 0 : MARK;
        if (p[i] != expected) return false;
    }
    return true;
}

static int check(enum zcl_slhdsa_param suite, size_t n)
{
    const size_t pklen = zcl_slhdsa_public_key_size(suite);
    const size_t sklen = zcl_slhdsa_secret_key_size(suite);
    const size_t siglen = zcl_slhdsa_signature_size(suite);
    struct request gen = {0}, sign = {0};
    const uint8_t msg[] = {0, 0xa5};
    memset(public_buf, MARK, sizeof(public_buf));
    memset(secret_buf, MARK, sizeof(secret_buf));
    memset(sig_buf, MARK, sizeof(sig_buf));
    enum zcl_slhdsa_status a = zcl_slhdsa_keygen(suite, partial_random, &gen,
        public_buf + GUARD, pklen, secret_buf + GUARD, sklen);
    bool gen_ok = a == ZCL_SLHDSA_ERR_RANDOM && gen.calls == 1 && gen.len == 3 * n
        && exact_wipe(public_buf, sizeof(public_buf), pklen)
        && exact_wipe(secret_buf, sizeof(secret_buf), sklen);
    uint8_t synthetic[ZCL_SLHDSA_MAX_SECRET_KEY_SIZE];
    memset(synthetic, MARK, sizeof(synthetic));
    enum zcl_slhdsa_status b = zcl_slhdsa_sign(suite, synthetic, sklen, msg,
        sizeof(msg), NULL, 0, partial_random, &sign, sig_buf + GUARD, siglen);
    bool sign_ok = b == ZCL_SLHDSA_ERR_RANDOM && sign.calls == 1 && sign.len == n
        && exact_wipe(sig_buf, sizeof(sig_buf), siglen);
    printf("suite=%u operation=key-generation callback-bytes=%zu status=%d %s\n",
           (unsigned)suite, gen.len, (int)a, gen_ok ? "PASS" : "FAIL");
    printf("suite=%u operation=hedged-sign callback-bytes=%zu status=%d %s\n",
           (unsigned)suite, sign.len, (int)b, sign_ok ? "PASS" : "FAIL");
    return (int)!gen_ok + (int)!sign_ok;
}

int main(void)
{
    int failures = check(ZCL_SLHDSA_SHAKE_128S, 16);
    failures += check(ZCL_SLHDSA_SHAKE_192S, 24);
    failures += check(ZCL_SLHDSA_SHAKE_256S, 32);
    return failures != 0;
}
