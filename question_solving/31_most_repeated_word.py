def count_frequency(orders):
    freq={}
    for dish in orders:
        if dish in freq:
            freq[dish]=freq[dish]+1
        else:
            freq[dish]=1
    return freq

orders=["Biryani","Dosa","Biryani","Burger","Biryani","Lassi","Burger"]
result=count_frequency(orders)
most_order_dish=max(result,key=result.get)
print(f"Most ordered dish is {most_order_dish} and today total order of this dish is {result[most_order_dish]}.")
