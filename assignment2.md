# Part 1

## Question 1

`ls chapter[0-1][0-9].txt`

Output:
```text
chapter01.txt 
chapter02.txt 
chapter03.txt 
chapter04.txt
chapter05.txt 
chapter06.txt 
chapter07.txt 
chapter08.txt 
chapter09.txt 
chapter10.txt 
chapter11.txt 
chapter12.txt 
```
## Question 2

First version:

`grep Dinah *[^r].txt`

Second version:

`grep Dinah [^o]*`

Output (the same):
```text
chapter01.txt:talking again. ‘Dinah’ll miss me very much to-night, I should think!’  
chapter01.txt:(Dinah was the cat.) ‘I hope they’ll remember her saucer of milk at  
chapter01.txt:tea-time. Dinah my dear! I wish you were down here with me! There are no  
chapter01.txt:Dinah, and saying to her very earnestly, ‘Now, Dinah, tell me the truth:  
chapter02.txt:about it. And yet I wish I could show you our cat Dinah: I think you’d  
chapter03.txt:‘I wish I had our Dinah here, I know I do!’ said Alice aloud, addressing 
chapter03.txt:‘And who is Dinah, if I might venture to ask the question?’ said the  
chapter03.txt:‘Dinah’s our cat. And she’s such a capital one for catching mice you  
chapter03.txt:‘I wish I hadn’t mentioned Dinah!’ she said to herself in a melancholy  
chapter03.txt:cat in the world! Oh, my dear Dinah! I wonder if I shall ever see you  
chapter04.txt:a rabbit! I suppose Dinah’ll be sending me on messages next!’ And she  
chapter04.txt:think,’ Alice went on, ‘that they’d let Dinah stop in the house if it  
chapter04.txt:out as loud as she could, ‘If you do. I’ll set Dinah at you!’  
chapters_all.txt:talking again. ‘Dinah’ll miss me very much to-night, I should think!’  
chapters_all.txt:(Dinah was the cat.) ‘I hope they’ll remember her saucer of milk at  
chapters_all.txt:tea-time. Dinah my dear! I wish you were down here with me! There are no  
chapters_all.txt:Dinah, and saying to her very earnestly, ‘Now, Dinah, tell me the truth:  
chapters_all.txt:about it. And yet I wish I could show you our cat Dinah: I think you’d  
chapters_all.txt:‘I wish I had our Dinah here, I know I do!’ said Alice aloud, addressing  
chapters_all.txt:‘And who is Dinah, if I might venture to ask the question?’ said the  
```
## Question 3

`grep -c Alice chapter[0-1][0-9].txt`

Output:
```text
chapter01.txt:28  
chapter02.txt:24  
chapter03.txt:23  
chapter04.txt:31  
chapter05.txt:35  
chapter06.txt:43  
chapter07.txt:51  
chapter08.txt:38  
chapter09.txt:51  
chapter10.txt:30  
chapter11.txt:16  
chapter12.txt:23  
```
## Question 4

in the .sh file

Output:
```text
chapter01.txt:28           212 chapter01.txt
chapter02.txt:24           201 chapter02.txt
chapter03.txt:23           244 chapter03.txt
chapter04.txt:31           261 chapter04.txt
chapter05.txt:35           296 chapter05.txt
chapter06.txt:43           317 chapter06.txt
chapter07.txt:51           339 chapter07.txt
chapter08.txt:38           303 chapter08.txt
chapter09.txt:51           317 chapter09.txt
chapter10.txt:30           299 chapter10.txt
chapter11.txt:16           258 chapter11.txt
chapter12.txt:23           283 chapter12.txt
          3330 total
```
## Question 5

`grep -c Alice chapter[0-1][0-9].txt > alice_lines.txt`

`wc -l chapter[0-1][0-9].txt > chapter_lines.txt`

`paste alice_lines.txt chapter_lines.txt`

`paste alice_lines.txt chapter_lines.txt | python3 assignment2.py`

the python program is in .py file

Output:
```text
0.1320754716981132
0.11940298507462686
0.0942622950819672
0.11877394636015326
0.11824324324324324
0.13564668769716087
0.1504424778761062
0.1254125412541254
0.1608832807570978
0.10033444816053512
0.06201550387596899
0.0812720848056537
```
# Part 2

## Question 6

`tr ' ' '\n' <tokenized.txt | sort | uniq -c `

Output:
```text
    450 !
     51 (
     56 )
     60 *
   2418 ,
    264 --
    989 .
    233 :
    194 ;
    202 ?
      7 [
      2 ]
      4 _
    631 a
      1 a-piece
      1 abide
      1 able
     94 about
      3 above
      1 absence
```
## Question 7

-n helps sort numerically and -r displays the highest frequencies first not the smallest (which are equal to 1 for many words at the beginning of the list, so it is not useful information).

# Part 3

## Question 8

`tr ' ' '\n' <tokenized.txt | sort | uniq -c| sed -E "s/^ +//g"`

Output:
```text
450 !
51 (
56 )
60 *
2418 ,
264 --
989 .
233 :
194 ;
202 ?
7 [
2 ]
4 _
631 a
1 a-piece
1 abide
1 able
94 about
3 above
1 absence
```

## Question 9
`tr ' ' '\n' <tokenized.txt | sort | uniq -c | sed -E "s/^ +//g"| cut -d " " -f1 |sort -rn | uniq -c | sort -r `

Output:
```text
   1151 1
    400 2
    227 3
    149 4
     93 5
     59 7
     59 6
     49 8
     35 10
     34 9
     26 13
     25 14
     20 11
     17 12
     13 15
     10 18
      9 25
      9 17
      9 16
      7 30
```
# Part 4
## Question 10
`paste one_token_per_line.txt one_token_per_line_shifted.txt | sort | uniq -c | sort -r | head -n20`

Output:
```text
    460 ,       and
    427 .       ‘
    397 ,       ’
    330 ’       said
    282 !       ’
    241 ’       ‘
    207 said    the
    199 ,       ‘
    188 .       ’
    169 ‘       i
    157 ?       ’
    129 of      the
    115 said    alice
    108 ’       the
     97 in      a
     83 ,       i
     82 and     the
     79 it      was
     78 in      the
     78 alice   ,
```

## Question 11

`tr ' ' '\n' < tokenized.txt > one_token.txt`

`tail -n+2 one_token.txt >one_token_shifted.txt`

`tail -n+3 one_token.txt >one_token_shifted_twice.txt`

`paste one_token.txt one_token_shifted.txt one_token_shifted_twice.txt | sort | uniq -c | sort -r`

Output:
```text
    216 ,       ’       said
    203 ’       said    the
    115 ’       said    alice
    110 .       ’       ‘
     69 .       ‘       i
     65 !       ’       said
     59 ,       ’       the
     54 *       *       *
     53 the     mock    turtle
     50 alice   .       ‘
     48 !       ’       ‘
     47 ’       ‘       i
     44 ?       ’       ‘
     42 ?       ’       said
     42 ,       and     the
     39 said    alice   ,
     35 ,       and     she
     33 said    alice   .
     32 ,       you     know
     31 ,       ’       she
```
## Question 12

`paste one_token.txt one_token_shifted.txt one_token_shifted_twice.txt | egrep -v -E "[[:punct:]]" | sort | uniq -c | sort -r`

Output:
```text
     53 the     mock    turtle
     30 the     march   hare
     29 said    the     king
     21 the     white   rabbit
     20 said    the     hatter
     19 said    to      herself
     19 said    the     mock
     18 said    the     caterpillar
     17 she     went    on
     17 she     said    to
     17 said    the     gryphon
     17 as      she     could
     15 said    the     duchess
     15 one     of      the
     14 said    the     cat
     12 said    the     queen
     12 minute  or      two
     11 there   was     a
     11 said    to      the
     11 out     of      the
```

## Question 13

`paste one_token.txt one_token_shifted.txt one_token_shifted_twice.txt | egrep -v -E "[[:punct:]]" |egrep -v -E "[[:punct:]]" | sort | uniq -c | sort -r | head -n10`

Output:
```text
     53 the     mock    turtle
     30 the     march   hare
     29 said    the     king
     21 the     white   rabbit
     20 said    the     hatter
     19 said    to      herself
     19 said    the     mock
     18 said    the     caterpillar
     17 she     went    on
     17 she     said    to
```
# Part 5
## Question 14

In case we treat "--" as two separate tokens:

`sed -E "s/[[:punct:]]/ & /g" < chapters_all.txt |sed -E "s/ +/ /g"| sed -E "s/([[:alnum:]]) - ([[:alnum:]])/\1-\2/g"|sed -E "s/^ //g" > chapters_tokenised.txt`

In case we treat "--" as one token:

`sed -E "s/[[:punct:]]/ & /g" < chapters_all.txt |sed -E "s/ +/ /g"| sed -E "s/([[:alnum:]]) - ([[:alnum:]])/\1-\2/g"|sed -E "s/^ //g"| sed -E "s/ - - / -- /g" > chapters_tokenised.txt`

Both versions with empty lines removed:

`sed -E "s/[[:punct:]]/ & /g" < chapters_all.txt |sed -E "s/ +/ /g"| sed -E "s/([[:alnum:]]) - ([[:alnum:]])/\1-\2/g"|sed -E "s/^ //g" |sed -E "/^$/d" > chapters_tokenised.txt`

`sed -E "s/[[:punct:]]/ & /g" < chapters_all.txt |sed -E "s/ +/ /g"| sed -E "s/([[:alnum:]]) - ([[:alnum:]])/\1-\2/g"|sed -E "s/^ //g"| sed -E "s/ - - / -- /g"|sed -E "/^$/d" > chapters_tokenised.txt`