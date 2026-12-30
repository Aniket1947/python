def selection_sort(prices):
    n=len(prices)
    for i in range(n):
        min_index=i
        for j in range(i+1,n):
            if prices[j] < prices[min_index]:
                print(prices[j],prices[min_index])
                min_index = j

        prices[i],prices[min_index]=prices[min_index] , prices[i]
    return prices

prices=[4,5,2,6,7,3,1]
print(selection_sort(prices))
