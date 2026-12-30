/* generates activation codes for non-WG3 versions of Swords of Chaos */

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

  strcpy(mask256, "29356898");
  strcpy(mask32, "18235133");
  strcpy(mask16, "83356743");
  strcpy(mask8, "32987150");
  strcpy(mask4, "30815952");
  strcpy(mask2, "58698734");

  strcpy(regnum, "51643649");

  for (i = 0; i != 8; ++i) {
    key[i] = 'A' + regnum[i] - '0';
    key[i] += mask2[i] - '0';
  }
  key[8] = 0;
  printf("%s\n", key);
}
