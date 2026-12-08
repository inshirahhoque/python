# GROCERY COST COMPARISON TOOL
print("=== GROCERY COST COMPARISON TOOL ===")

# ---------- PART 1: what did this week's shop cost per person? ----------
rice_price = 15           # (given)
milk_price = 7            # (given)
fruit_price = 11          # (given)
number_of_baskets = 3     # (given)
family_members = 5        # (given)

# add the three price first, then multiply by the baskets, then divide by the family members.
# you need  parenttheses. print the result in a sentence.
cost_per_person = (rice_price + milk_price + fruit_price) * number_of_baskets / family_members
print(f"The cost per person for this week's shop is: ${cost_per_person:.2f}")

# ---------- PART 2: can the items be shared equally? ------------ 

shared_equally = (number_of_baskets % family_members == 0)