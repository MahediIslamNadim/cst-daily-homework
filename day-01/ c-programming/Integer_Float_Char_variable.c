#include <stdio.h>

int main(void) {
    int age = 18;               /* int data type */
    float gpa = 2.78f;          /* float data type */
    const char name[] = "Nadim"; /* char array (string) */

    printf("---------------------- OUTPUT ----------------------\n");
    printf("Your age : %d\n", age);
    printf("Your GPA : %.2f\n", gpa);
    printf("Your name: %s\n", name);
    return 0;
}
