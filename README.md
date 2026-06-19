# polyglot-utils

Librería multilingüe con 3 componentes independientes de utilidades.

## 📁 Estructura

```
polyglot-utils/
├── math_utils.py      # Python — funciones matemáticas
├── string_utils.js    # Node.js — manipulación de strings
├── stats.go           # Go — estadísticas sobre enteros
└── README.md
```

## 🐍 math_utils.py (Python)

| Función | Descripción | Ejemplo |
|---------|-------------|---------|
| `factorial(n)` | Factorial de n (n≥0) | `factorial(6)` → `720` |
| `is_prime(n)` | Verifica si n es primo (n≥2) | `is_prime(7)` → `True` |
| `fib(n)` | n-ésimo Fibonacci (0-indexed) | `fib(10)` → `55` |

**Uso:**
```python
from math_utils import factorial, is_prime, fib
print(factorial(6))   # 720
print(is_prime(7))    # True
print(fib(10))        # 55
```

## 🟢 string_utils.js (Node.js)

| Función | Descripción | Ejemplo |
|---------|-------------|---------|
| `reverse(s)` | Invierte el string | `reverse('hola')` → `'aloh'` |
| `isPalindrome(s)` | ¿Es palíndromo? (ignora espacios y case) | `isPalindrome('reconocer')` → `true` |
| `wordCount(s)` | Número de palabras | `wordCount('hola mundo')` → `2` |

**Uso:**
```javascript
const { reverse, isPalindrome, wordCount } = require('./string_utils');
console.log(reverse('hola'));            // 'aloh'
console.log(isPalindrome('reconocer'));  // true
console.log(wordCount('hola mundo'));    // 2
```

## 🔵 stats.go (Go)

| Función | Descripción | Ejemplo |
|---------|-------------|---------|
| `mean(nums)` | Media aritmética de []int | `mean([]int{2,4,6})` → `4.0` |
| `max(nums)` | Valor máximo de []int | `max([]int{2,4,6})` → `6` |
| `min(nums)` | Valor mínimo de []int | `min([]int{2,4,6})` → `2` |

**Uso:**
```bash
go run stats.go
# mean([2 4 6]) = 4.00
# max([2 4 6]) = 6
# min([2 4 6]) = 2
```

---

Proyecto generado automáticamente como demostración multilingüe.
