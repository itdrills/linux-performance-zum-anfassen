#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

int main(int argc, char **argv)
{
    size_t reserviert = (size_t)atol(argv[1]) * 1024 * 1024;
    size_t benutzt    = (size_t)atol(argv[2]) * 1024 * 1024;
    char *p = malloc(reserviert);
    if (p == NULL) {
        perror("malloc");
        return 1;
    }
    memset(p, 1, benutzt);              /* nur diesen Teil wirklich anfassen */
    printf("PID %d: %zu MiB reserviert, %zu MiB benutzt (Probe: %d)\n",
           getpid(), reserviert >> 20, benutzt >> 20, benutzt ? p[benutzt - 1] : 0);
    fflush(stdout);
    pause();                            /* warten, bis jemand uns beendet */
    return 0;
}
