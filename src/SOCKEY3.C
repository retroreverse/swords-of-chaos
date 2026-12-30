/* generates activation codes for WG3 versions of SoC Annex */

#include <stdio.h>
#include <string.h>

void main(void) {
  char mask[9];
  char regnum[9];
  char key[9];
  int i;

  strcpy(mask, "39012756");
  strcpy(regnum, "53589057");

  for (i = 0; i != 8; ++i) {
    key[i] = 'A' + regnum[i] - '0';
    key[i] += mask[i] - '0';
  }
  key[8] = 0;
  printf("%s\n", key);
}
