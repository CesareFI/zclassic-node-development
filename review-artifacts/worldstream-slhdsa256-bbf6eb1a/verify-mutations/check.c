#include "slhdsa/slhdsa.h"
#include <inttypes.h>
#include <stdio.h>
#include <string.h>

enum { SIG_BYTES = ZCL_SLHDSA_SHAKE_256S_SIGNATURE_SIZE, SAMPLES = 64 };
struct field { size_t length; uint8_t bytes[SIG_BYTES + 1]; };
static struct field seed, pk, sk, msg, ctx, sig;
static uint32_t state = UINT32_C(0xa41f0256);

/* Only chooses reproducible test locations and bit positions. */
static uint32_t sample(void)
{
    state ^= state << 13;
    state ^= state >> 17;
    state ^= state << 5;
    return state;
}

static bool load_fixture_field(struct field *f, size_t expected)
{
    uint8_t header[2];
    if (fread(header, 1, 2, stdin) != 2) return false;
    f->length = (size_t)header[0] * 256 + header[1];
    return expected == f->length && expected <= sizeof(f->bytes)
        && fread(f->bytes, 1, expected, stdin) == expected;
}

static enum zcl_slhdsa_status verify(enum zcl_slhdsa_param suite, size_t length)
{
    return zcl_slhdsa_verify(suite, pk.bytes, pk.length, msg.bytes, msg.length,
                             ctx.bytes, ctx.length, sig.bytes, length);
}

static int mutations(const char *label, struct field *f)
{
    int failures = 0;
    for (unsigned i = 0; i < SAMPLES; i++) {
        const size_t index = sample() % f->length;
        const uint8_t mask = (uint8_t)(1u << (sample() % 8));
        f->bytes[index] ^= mask;
        enum zcl_slhdsa_status status = verify(ZCL_SLHDSA_SHAKE_256S, SIG_BYTES);
        f->bytes[index] ^= mask;
        if (status != ZCL_SLHDSA_ERR_VERIFY) {
            fprintf(stderr, "%s iteration=%u byte=%zu mask=%u status=%d\n",
                    label, i, index, mask, (int)status);
            failures++;
        }
    }
    printf("%s expected=ERR_VERIFY ran=%u failures=%d\n", label, SAMPLES, failures);
    return failures;
}

int main(void)
{
    if (!load_fixture_field(&seed, 0) || !load_fixture_field(&pk, 64)
        || !load_fixture_field(&sk, 0) || !load_fixture_field(&msg, 2065)
        || !load_fixture_field(&ctx, 154) || !load_fixture_field(&sig, SIG_BYTES)
        || getchar() != EOF) return 2;
    if (verify(ZCL_SLHDSA_SHAKE_256S, SIG_BYTES) != ZCL_SLHDSA_OK) return 3;
    int failures = mutations("public_key", &pk);
    failures += mutations("message", &msg);
    failures += mutations("context", &ctx);
    failures += mutations("signature", &sig);
    const size_t lengths[] = {0, 1, SIG_BYTES - 1, SIG_BYTES + 1};
    for (size_t i = 0; i < sizeof(lengths) / sizeof(lengths[0]); i++) {
        enum zcl_slhdsa_status status = verify(ZCL_SLHDSA_SHAKE_256S, lengths[i]);
        printf("signature_bytes=%zu expected=ERR_LENGTH status=%d\n", lengths[i], (int)status);
        failures += status != ZCL_SLHDSA_ERR_LENGTH;
    }
    enum zcl_slhdsa_status wrong_suite = verify(ZCL_SLHDSA_SHAKE_192S, SIG_BYTES);
    failures += wrong_suite != ZCL_SLHDSA_ERR_LENGTH;
    failures += verify(ZCL_SLHDSA_SHAKE_256S, SIG_BYTES) != ZCL_SLHDSA_OK;
    printf("wrong_suite_status=%d failures=%d total_calls=263\n", (int)wrong_suite, failures);
    return failures != 0;
}
