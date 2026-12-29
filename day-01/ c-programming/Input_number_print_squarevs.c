#include <stdio.h>

int main(void) {
    long long num;
    printf("Enter your number: ");
    if (scanf("%lld", &num) != 1) {
        fprintf(stderr, "Invalid input. Please enter an integer.\n");
        return 1;
    }

    long long square = num * num;
    printf("Square of %lld is %lld\n", num, square);
    return 0;
}
