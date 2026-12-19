w = 8.0
learning_rate = 0.1
steps = 10

print(f"{'Step':<6} {'Weight':<10} {'Loss'}")
print("-" * 30)

for step in range(steps):
    loss = (w - 10) ** 2
    derivative = 2 * (w - 10)
    
    w = w - learning_rate * derivative
    
    print(f"{step+1:<6} {w:<10.4f} {loss:.4f}")