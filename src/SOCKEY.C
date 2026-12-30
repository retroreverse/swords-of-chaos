/* generates activation codes for non-WG3 versions of SoC Annex */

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

  strcpy(mask256, "47189342");
  strcpy(mask32, "74510972");
  strcpy(mask16, "51209427");
  strcpy(mask8, "86048719");
  strcpy(mask4, "94751023");
  strcpy(mask2, "59619237");

  strcpy(regnum, "81299907");

  for (i = 0; i != 8; ++i) {
    key[i] = 'A' + regnum[i] - '0';
    key[i] += mask32[i] - '0';
  }
  key[8] = 0;
  printf("%s\n", key);
}
