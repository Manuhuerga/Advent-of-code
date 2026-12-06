#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_LINES 10000
#define MAX_LEN   4096

static char lines[MAX_LINES][MAX_LEN];
static int n_lines = 0;

static long part1(void) {
    return 0;
}

static long part2(void) {
    return 0;
}

int main(int argc, char **argv) {
    const char *path = argc > 1 ? argv[1] : "input.txt";
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); return 1; }
    while (n_lines < MAX_LINES && fgets(lines[n_lines], MAX_LEN, f)) {
        lines[n_lines][strcspn(lines[n_lines], "\r\n")] = '\0';
        n_lines++;
    }
    fclose(f);

    printf("Part 1: %ld\n", part1());
    printf("Part 2: %ld\n", part2());
    return 0;
}
