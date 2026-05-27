%{
#include <stdio.h>
#include <stdlib.h>

extern char *yytext;
int yylex();
int yyerror(char *s);
%}

%token ID NUM

%left '+' '-'
%left '*' '/'

%%

expr : expr '+' expr   { printf("+ "); }
     | expr '-' expr   { printf("- "); }
     | expr '*' expr   { printf("* "); }
     | expr '/' expr   { printf("/ "); }
     | '(' expr ')'
     | ID              { printf("%s ", yytext); }
     | NUM             { printf("%s ", yytext); }
     ;

%%

int main() {
    printf("Enter Infix Expression:\n");
    yyparse();
    return 0;
}

int yyerror(char *s) {
    printf("Error: %s\n", s);
    return 0;
}