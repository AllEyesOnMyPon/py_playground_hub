a=ord('a')
alph=[chr(i) for i in range(a,a+26)]
size = int(input("Size: "))
height = size * 2 - 1
width = size * 4 - 3
alph_rev = alph[::-1][-size:]

for i in range(height):
    center_index = size - 1 - abs(size - 1 - i) + 1
    l_half = alph_rev[0:center_index]
    r_half = alph_rev[0:center_index-1][::-1]
    full = l_half + r_half
    print('-'.join(full).center(width, '-'))