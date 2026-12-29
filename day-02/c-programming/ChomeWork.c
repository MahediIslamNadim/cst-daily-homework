#include <stdio.h>

static int is_leap_year(int year) {
    return (year % 4 == 0 && year % 100 != 0) || (year % 400 == 0);
}

int main(void) {
    /* Task 1: Positive, Negative, or Zero */
    int num;
    printf("Enter a number: ");
    if (scanf("%d", &num) != 1) {
        fprintf(stderr, "Invalid integer input.\n");
        return 1;
    }
    if (num > 0) {
        printf("Positive\n");
    } else if (num < 0) {
        printf("Negative\n");
    } else {
        printf("Zero\n");
    }

    /* Task 2: Leap Year Checker */
    int year;
    printf("Enter a year: ");
    if (scanf("%d", &year) != 1 || year <= 0) {
        fprintf(stderr, "Invalid year. Please enter a positive integer.\n");
        return 1;
    }
    printf("%s\n", is_leap_year(year) ? "Leap year" : "Not leap year");

    /* Task 3: Largest of Three Numbers */
    int a, b, c;
    printf("Enter three integers (a b c): ");
    if (scanf("%d %d %d", &a, &b, &c) != 3) {
        fprintf(stderr, "Invalid input. Please enter three integers.\n");
        return 1;
    }
    int largest = a;
    if (b > largest) {
        largest = b;
    }
    if (c > largest) {
        largest = c;
    }
    printf("Largest: %d\n", largest);

    return 0;
}
