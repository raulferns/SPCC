%{
#include <stdio.h>
FILE *yyin;
%}

%%

[a-zA-Z_][a-zA-Z0-9_]*   { printf("Identifier : %s\n", yytext); }

[0-9]+                   { printf("Number : %s\n", yytext); }

[+\-*/=<>]               { printf("Operator : %s\n", yytext); }

[{}]                     { printf("Curly Brace : %s\n", yytext); }

[();,]                   { printf("Separator : %s\n", yytext); }

[ \t\n]+                 ;   /* Ignore whitespace */

.                         { printf("Other : %s\n", yytext); }

%%

int main(int argc, char *argv[])
{
    if(argc > 1)
    {
        yyin = fopen(argv[1], "r");

        if(!yyin)
        {
            printf("Cannot open file\n");
            return 1;
        }
    }
    else
    {
        printf("Usage: ./a.out input.c\n");
        return 1;
    }

    yylex();

    return 0;
}

int yywrap()
{
    return 1;
}