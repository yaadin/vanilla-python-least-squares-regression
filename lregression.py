import math

def least_squares(xy : list[list[float]]):   
    avgx = 0
    avgy = 0
    for i in xy: 
        avgx += i[0]
        avgy += i[1]
    
    avgx = avgx/len(xy)
    avgy= avgy/len(xy)

    top = 0
    bottom = 0

    for i in xy:
        top += (i[0] - avgx)*(i[1] - avgy)
        bottom += (i[0] - avgx)**2

    if bottom == 0:
        return "B1 is undefined"
    
    b1 = top/bottom
    b0 = avgy - b1 * avgx

    print(f"{b1}x + {b0}")

    return assess_accuracy(b1, b0, bottom, xy, avgy)

def assess_accuracy(b1, b0, bottom, xy, avgy):
    rss = 0
    tss = 0
    for i in xy: 
        rss += (i[1] - (b1*i[0] + b0))**2
        tss += (i[1] - avgy)**2

    r2 = 1 - (rss / tss) if tss != 0 else 0

    if len(xy) <= 2:
        return "Not enough data points to calculate SE or t-test"
    
    se_b1 = ((rss/(len(xy) -2))/bottom)**0.5
    conf_95 = not (b1 + 2* se_b1 > 0 and b1 - 2*se_b1 < 0)
    if se_b1 == 0:
        return {
            "b1": b1,
            "b0": b0,
            "SE_b1": se_b1,
            "t": None,
            "p_value": 0,
            "significant_0.01": True,
            "95 percent interval of confedence" : conf_95,
            "r2" : r2 
        }
    t = b1/se_b1

    def normal_cdf(t):
        return 0.5 * (1 + math.erf(t / math.sqrt(2)))

    def t_to_p_approx(t):
        return 2 * (1 - normal_cdf(abs(t)))
    
    p = t_to_p_approx(t)


    return {
        "b1": b1,
        "b0": b0,
        "SE_b1": se_b1,
        "t": t,
        "p_value": p,
        "significant_0.01": p < 0.01,
        "95 percent interval of confedence contains 0" : conf_95,
        "r2" : r2
    }


if __name__ == "__main__":
    data = [[1, 2], [2, 3], [3, 5], [4, 4], [5, 6]]
    results = least_squares(data)
    print(results)

