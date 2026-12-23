/* First board test: one image, compare class and all four scores with Python.
   Not yet run on a real board. */
#include <stdio.h>
#include "cnn_accel.h"
#include "img.h"            /* RGB[3072] = one dog photo, GOLD[4] = Python scores */

int main(void)
{
    static const char *name[4] = {"cat", "deer", "dog", "horse"};
    int ok = 1, c = cnn_run(RGB);
    for (int i = 0; i < 4; i++) {
        int32_t z = (int32_t)CNN_REG(CNN_LOGIT0 + 4 * i);
        printf("%s: %d (Python: %d)\n", name[i], (int)z, (int)GOLD[i]);
        ok &= (z == GOLD[i]);
    }
    printf("class %s, %u cycles, %s\n", name[c], (unsigned)CNN_REG(CNN_CYCLES), ok ? "MATCH" : "MISMATCH");
    return 0;
}
