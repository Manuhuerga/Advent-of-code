#include <stdio.h>
#include <string.h>

#define MAX 256

static char map[MAX][MAX];
static int rows = 0;
static int cols = 0;

/* 1 if (r, c) is inside the map and holds a tree */
static int is_tree(int r, int c) {
    return r >= 0 && r < rows && c >= 0 && c < cols && map[r][c] == '#';
}

/* Grid-aligned squares: (r, c) is the top-left corner, side d */
static long part1(void) {
    long count = 0;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < cols; c++)
            if (map[r][c] == '#')
                for (int d = 1; r + d < rows && c + d < cols; d++)
                    if (is_tree(r + d, c) && is_tree(r, c + d) && is_tree(r + d, c + d))
                        count++;
    return count;
}

/* Any rotation: (r, c) -> (r2, c2) is one side, rotate it 90 degrees for the other */
static long part2(void) {
    long count = 0;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < cols; c++) {
            if (map[r][c] != '#') continue;
            for (int r2 = r; r2 < rows; r2++)
                for (int c2 = c + 1; c2 < cols; c2++) {
                    if (map[r2][c2] != '#') continue;
                    int dr = r2 - r;
                    int dc = c2 - c;
                    if (is_tree(r2 - dc, c2 + dr) && is_tree(r - dc, c + dr))
                        count++;
                }
        }
    return count;
}

int main(int argc, char **argv) {
    const char *path = argc > 1 ? argv[1] : "input.txt";
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); return 1; }

    char line[MAX + 2];
    while (rows < MAX && fgets(line, sizeof line, f)) {
        line[strcspn(line, "\r\n")] = '\0';
        if (line[0] == '\0') continue;
        strcpy(map[rows], line);
        cols = strlen(line);
        rows++;
    }
    fclose(f);

    printf("Part 1: %ld\n", part1());
    printf("Part 2: %ld\n", part2());
    return 0;
}
