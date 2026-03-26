#Format Specifiers = {value:flags} format a value based on what flags are inserted.

price1 = 322222.14159
price2 = -93387.65345
price3 = 123241.34

# .(number)f = round to that many decimal places. (fixed position)
print(f"Price1 is ${price1:.2f}")
print(f"Price2 is ${price2:.3f}")
print(f"Price3 is ${price3:.1f}")

# :(number) = allocate that many spaces
print(f"Price1 is ${price1:10}")
print(f"Price2 is ${price2:15}")
print(f"Price3 is ${price3:3}")
print(f"Price3 is ${price3:5}")
print(f"Price3 is ${price3:6}")

# :03 = allocate and zero pad that many spaces.
print(f"Price1 is ${price1:010}")
print(f"Price2 is ${price2:015}")
print(f"Price3 is ${price3:03}")
print(f"Price3 is ${price3:05}")
print(f"Price3 is ${price3:06}")

# :< = left justify
print(f"Price1 is ${price1:<10}")
print(f"Price2 is ${price2:<15}")
print(f"Price3 is ${price3:<3}")

# :> = right justify
print(f"Price1 is ${price1:>10}")
print(f"Price2 is ${price2:>15}")
print(f"Price3 is ${price3:>3}")

# :^ = center align
print(f"Price1 is ${price1:^10}")
print(f"Price2 is ${price2:^15}")
print(f"Price3 is ${price3:^3}")

# :+ = use a plus sign to indicate positive value
print(f"Price1 is ${price1:+10}")
print(f"Price2 is ${price2:+15}")
print(f"Price3 is ${price3:+3}")

# := = place sign to leftmost position
print(f"Price1 is ${price1:=10}")
print(f"Price2 is ${price2:=}")
print(f"Price3 is ${price3:=}")

# : = insert a space before positive numbers
print(f"Price1 is ${price1: }")
print(f"Price2 is ${price2: }")
print(f"Price3 is ${price3: }")

# :, = comma seperator
print(f"Price1 is ${price1:,}")
print(f"Price2 is ${price2:,}")
print(f"Price3 is ${price3:,}")

# we can mix specificers
print(f"Price1 is ${price1:+,.2f}")
print(f"Price2 is ${price2:+,.2f}")
print(f"Price3 is ${price3:+,.2f}")



