print("Aproximações de π usando a série de Leibniz")
print("=" * 50)

pi_approx = 0

for n in range(15):
    
    termo = (-1)**n / (2*n + 1)
    pi_approx += termo
    
    pi_valor = 4 * pi_approx
    
    print(f"Aproximação {n+1:2d}: π ≈ {pi_valor:.10f}")

print("=" * 50)
print(f"Valor real de π: {3.14159265358979:.10f}")
