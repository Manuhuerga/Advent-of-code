#include <stdio.h>

#define MAX_VALUES 10000
int values[MAX_VALUES];
int counts[MAX_VALUES];
int n_values = 0;

void add_number(int number) {
    for (int i = 0; i < n_values; i++) {
        if (values[i] == number) {
            counts[i]++;
            return;
        }
    }
    values[n_values] = number;
    counts[n_values] = 1;
    n_values++;
}


int multiply_top3(int most) {
    int used[MAX_VALUES] = {0};
    int result = 1;

    for (int k = 0; k < 3; k++) {
        int best = -1;
        for (int i = 0; i < n_values; i++) {
            if (used[i]) {
                continue;
            }
            if (best == -1
                || (most && counts[i] > counts[best])
                || (!most && counts[i] < counts[best])) {
                best = i;
            }
        }
        used[best] = 1;
        result *= values[best];
    }
    return result;
}

int main(void) {
    FILE *file = fopen("input.txt", "r");

    int number;
    // fscan returns 1 when the file reach the end
    while (fscanf(file, "%d", &number) == 1) {
        add_number(number);
    }
    fclose(file);
    for (int i =0; i < n_values; i++) {
        printf("%d: %d\n", values[i], counts[i]);
    }   

    // printf("Part 1: %d\n", multiply_top3(1));
    // printf("Part 2: %d\n", multiply_top3(0));
    return 0;
}
