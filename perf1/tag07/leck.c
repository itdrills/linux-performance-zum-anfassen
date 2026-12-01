#include <stdlib.h>
#include <string.h>
#include <unistd.h>

/* Liest einen "Eintrag" und gibt eine Kopie zurück. */
static char *lade_eintrag(int n)
{
    char *kopie = malloc(4096);
    memset(kopie, n & 0xff, 4096);
    return kopie;
}

/* Verarbeitet einen Eintrag – und vergisst bei jedem zehnten das free(). */
static void verarbeite(int n)
{
    char *e = lade_eintrag(n);
    if (n % 10 != 0)
        free(e);
}

int main(void)
{
    for (int n = 0; ; n++) {
        verarbeite(n);
        usleep(100);
    }
}
