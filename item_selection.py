# item_selection.py
# Group ID: G093
# Problem: Fractional Knapsack (Greedy Method) for Item Selection



def insert_item(lst, item, capacity=None):
    """ Insert item into list if capacity not exceeded. """
    if capacity is not None and len(lst) >= capacity:
        raise ValueError("Insert Error: Data structure capacity is full.")
    lst.append(item)


def delete_item(lst):
    """ Delete item from list if not empty. """
    if len(lst) == 0:
        raise ValueError("Delete Error: Data structure is empty.")
    return lst.pop(0)   


# -------------------------------------------------------
# Main Fractional Knapsack Function
# -------------------------------------------------------
def fractional_knapsack(input_file, output_file):
    try:
        # Read all lines from the input file
        with open(input_file, "r") as f:
            lines = [line.strip() for line in f if line.strip()]

        # Validate file format (must have at least 2 header lines)
        if len(lines) < 2:
            raise ValueError("Input file format is invalid.")

        # Read number of food items
        try:
            n = int(lines[0].split(":")[1].strip())
        except:
            raise ValueError("Invalid food item count in input file.")

        # Read maximum bag weight
        try:
            max_weight = float(lines[1].split(":")[1].strip())
            if max_weight <= 0:
                raise ValueError("Maximum bag weight must be positive.")
        except:
            raise ValueError("Invalid maximum bag weight in input file.")

        # Read the food item data into a list
        items = []
        for i in range(2, 2 + n):
            try:
                parts = [p.strip() for p in lines[i].split("/")]
                name = parts[0]
                qty = float(parts[1])
                cal_per_kg = float(parts[2])
                if qty < 0 or cal_per_kg < 0:
                    raise ValueError("Negative quantity or calorie value found.")
                insert_item(items, (name, qty, cal_per_kg), capacity=n)
            except IndexError:
                raise ValueError(f"Invalid data format on line {i+1}.")
            except ValueError:
                raise ValueError(f"Invalid numeric value on line {i+1}.")

        # Sort items by calorie density in descending order
        items_sorted = sorted(items, key=lambda x: x[2], reverse=True)

        remaining_capacity = max_weight
        total_calories = 0.0
        # Maintain selection ratios in original order
        ratios = [(name, 0.0) for name, _, _ in items]

        # Greedy selection using insert & delete
        temp_list = []
        for item in items_sorted:
            insert_item(temp_list, item)  # insert sorted item

        while len(temp_list) > 0 and remaining_capacity > 0:
            name, qty, cal_per_kg = delete_item(temp_list)  # delete from list
            if qty <= remaining_capacity:
                take = qty
            else:
                take = remaining_capacity
            remaining_capacity -= take
            total_calories += take * cal_per_kg

            # Update ratio in original order
            for idx in range(len(ratios)):
                if ratios[idx][0] == name:
                    ratios[idx] = (name, round(take / qty, 2) if qty > 0 else 0.0)
                    break

        # Write output to file
        with open(output_file, "w") as out:
            out.write(f"Total Calories: {int(total_calories)}\n")
            out.write("Food Item selection Ratio:\n")
            for name, ratio in ratios:
                out.write(f"{name}: {ratio}\n")

    except Exception as e:
        # Write error message to output file
        with open(output_file, "w") as out:
            out.write(f"Error: {str(e)}\n")


# -------------------------------------------------------
# Runtime Analysis (Asymptotic Notation)
# -------------------------------------------------------
# Let n = number of items
# - Reading input: O(n)
# - Inserting items: O(n)
# - Sorting by calorie density: O(n log n)
# - Greedy selection:
#       delete_item uses pop(0). In Python lists this is O(n), 
#       but conceptually for this assignment (list as a queue). We treat delete as O(1).
#       ratio update is O(n) (linear search in ratios)
#       repeated for n items => O(n^2)
# Overall Runtime: O(n^2), dominated by the ratio update loop
# (even if delete_item is O(n), complexity remains O(n^2)).


if __name__ == "__main__":
    fractional_knapsack("inputPS1.txt", "outputPS1.txt")