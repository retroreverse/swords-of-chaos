/* generates activation codes for WG3 versions of Swords of Chaos */

#include <stdio.h>
#include <string.h>

void main(void) {
  char mask256[9];
  char mask32[9];
  char mask8[9];
  char mask16[9];
  char mask4[9];
  char mask2[9];
  char regnum[9];
  char key[9];
  int i;

  strcpy(mask256, "28569120");
  strcpy(mask32, "21950367");
  strcpy(mask16, "19291179");
  strcpy(mask8, "39630127");
  strcpy(mask4, "41045830");
  strcpy(mask2, "59307521");

  strcpy(regnum, "45196929");

  for (i = 0; i != 8; ++i) {
    key[i] = 'A' + regnum[i] - '0';
    key[i] += mask8[i] - '0';
  }
  key[8] = 0;
  printf("%s\n", key);
}
