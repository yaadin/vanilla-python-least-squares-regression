def transpose(x : list[list[float]]):
    output = []
    r = 0
    c = 0
    temp = []
    while c < len(x[0]):
        temp.append(x[r][c])
        r += 1
        if r >= len(x):
            output.append(temp)
            temp = []
            r = 0
            c += 1
           
    return output
            

def inverse_simple(A):
    n = len(A)
    for i in range(n):
        A[i] += [1 if i == j else 0 for j in range(n)]
    
    for i in range(n):
        diag = A[i][i]
        for j in range(2*n):
            A[i][j] /= diag
        for k in range(n):
            if k != i:
                factor = A[k][i]
                for j in range(2*n):
                    A[k][j] -= factor * A[i][j]
    
    return [row[n:] for row in A]


def vectorsum(x : list,y : list):
    output = []
    for i in range(len(x)):
        output.append(x[i] + y[i])
    return output

def scale(x : float, y : list):
    output = []
    for i in y:
        output.append(i * x)
    return output


def mmult(x1, x2):
    output = []
    for i in x1:
        row = [0 for _ in range(len(x2[0]))]
        for j in range(len(i)):
            temp = scale(i[j], x2[j])
            row = vectorsum(row, temp)
        output.append(row)
    return output


def multiple_regression(X : list[list[float]]):
    temp = []
    for i in X:
        temp.append(i.pop(-1))
    outputs = transpose([temp])

    for row in X:
        row.insert(0, 1)

    Xt = transpose(X)
    predicted_weights = mmult(inverse_simple(mmult(Xt, X)), mmult(Xt, outputs))
    
    outputstring = f"y = {predicted_weights[0][0]}"
    for i in range(1, len(predicted_weights)):
        temp = f" + {predicted_weights[i][0]}x{i}"
        outputstring += temp

    return outputstring

data = [
    [1, 3, 10],
    [2, 5, 14],
    [3, 7, 18],
    [4, 10, 25],
    [5, 13, 30],
]
print(multiple_regression(data))



