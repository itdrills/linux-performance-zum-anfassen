#include <stdio.h>
#include <string.h>
#include <stdlib.h>

/* Ersetzt jedes Zeichen c in text durch '_' und zählt die Ersetzungen. */
static long ersetze(char *text, char c)
{
    long n = 0;
    for (size_t i = 0; i < strlen(text); i++) {   /* strlen in jeder Runde! */
        if (text[i] == c) {
            text[i] = '_';
            n++;
        }
    }
    return n;
}

/* Baut einen Text aus laenge zufälligen Kleinbuchstaben. */
static char *baue_text(size_t laenge)
{
    char *t = malloc(laenge + 1);
    for (size_t i = 0; i < laenge; i++)
        t[i] = (char)('a' + rand() % 26);
    t[laenge] = '\0';
    return t;
}

int main(void)
{
    long summe = 0;
    for (int runde = 0; runde < 200; runde++) {
        char *text = baue_text(20000);
        summe += ersetze(text, 'e');
        free(text);
    }
    printf("ersetzt: %ld\n", summe);
    return 0;
}
