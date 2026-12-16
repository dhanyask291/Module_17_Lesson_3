member_name=input("Enter your real member name:")
club_name=input("Enter your club name:")

member_number=8
points_number=9.5
is_active=True

print("Member Name:",member_name,"->type:",type(member_name))
print("Points:",points_number,"->type:",type(points_number))
print("Is active:",is_active,"->type:",type(is_active))

member_number_text=str(member_number)
points_text=str(points_number)

print("Member Number as Text:",member_number_text,"->type:",type(member_number_text))
print("Points as Text:",points_text,"->type:",type(points_text))



first_three= member_name[0:3]
last_letter=club_name[-1]
code_name=first_three+last_letter+member_number_text

print(code_name)

line_1="MEMBER NAME:"+member_name.upper()
line_2="POINTS:"+points_text
line_3="CLUB"+club_name
line_4="CODE NAME"+code_name




print("=====CLUB BADGE=====")
print(line_1,"\n",line_2, "\n", line_3,"\n" ,line_4)

