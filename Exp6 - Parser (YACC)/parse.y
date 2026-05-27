%{
#include <stdio.h>
#include <stdlib.h>

extern int yylex();
void yyerror(const char *s);
%}

%token NUMBER VARIABLE

%left '+' '-'
%left '*' '/' '%'

%%

S : VARIABLE '=' E
    {
        printf("\nValid Arithmetic Expression\n");
        return 0;
    }
    ;

E : E '+' E
  | E '-' E
  | E '*' E
  | E '/' E
  | E '%' E
  | '(' E ')'
  | NUMBER
  | VARIABLE
  ;

%%

int main()
{
    printf("Enter Expression:\n");
    yyparse();
    return 0;
}

void yyerror(const char *s)
{
    printf("\nInvalid Arithmetic Expression\n");
}