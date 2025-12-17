item_quantity = int(input("Enter number of items: "))
print(item_quantity)

current_package_weight = 0
packages_sent = 0
total_weight = 0
total_unused = 0
max_unused = 0
package_with_max_unused = 0

while item_quantity > 0:
    item_weight = int(input("Enter item weight (0 to stop): "))

    if item_weight == 0:
        break

    # checking package weight within the cycle
    if current_package_weight + item_weight > 20:
        print("Send the package")
        packages_sent += 1
        total_weight += current_package_weight
        current_package_weight = item_weight  # začni nový balík s touto položkou

        unused = 20 - current_package_weight
        total_unused += unused
        if unused > max_unused:
            max_unused = unused
            package_with_max_unused = packages_sent

            current_package_weight = item_weight

    else:
        print("Add the item to the current package")
        current_package_weight += item_weight

    print(f"Item weight: {item_weight}")
    item_quantity -= 1

#  sending of the last package
if current_package_weight > 0:
    print(f"Send the last package with weight {current_package_weight} kg")
    packages_sent += 1
    total_weight += current_package_weight

    unused = 20 - current_package_weight
    total_unused += unused
    if unused > max_unused:
        max_unused = unused
        package_with_max_unused = packages_sent
