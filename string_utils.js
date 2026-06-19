/**
 * string_utils.js — Utilidades para manipulación de strings.
 * Módulo CommonJS con funciones puras.
 */

/**
 * Invierte el string dado.
 * @param {string} s - El string a invertir.
 * @returns {string} El string invertido.
 * @throws {TypeError} Si s no es de tipo string.
 */
function reverse(s) {
    if (typeof s !== 'string') {
        throw new TypeError('reverse: se esperaba un string');
    }
    return s.split('').reverse().join('');
}

/**
 * Verifica si un string es palíndromo (ignorando espacios y mayúsculas/minúsculas).
 * @param {string} s - El string a evaluar.
 * @returns {boolean} true si s es palíndromo, false en caso contrario.
 * @throws {TypeError} Si s no es de tipo string.
 */
function isPalindrome(s) {
    if (typeof s !== 'string') {
        throw new TypeError('isPalindrome: se esperaba un string');
    }
    // Eliminar espacios y normalizar a minúsculas
    const limpio = s.replace(/\s+/g, '').toLowerCase();
    return limpio === limpio.split('').reverse().join('');
}

/**
 * Cuenta el número de palabras en un string, separadas por whitespace.
 * @param {string} s - El string cuyas palabras se contarán.
 * @returns {number} La cantidad de palabras.
 * @throws {TypeError} Si s no es de tipo string.
 */
function wordCount(s) {
    if (typeof s !== 'string') {
        throw new TypeError('wordCount: se esperaba un string');
    }
    const trimmed = s.trim();
    if (trimmed === '') {
        return 0;
    }
    return trimmed.split(/\s+/).length;
}

// --- Bloque de demostración ---
if (require.main === module) {
    console.log("reverse('hola') =", reverse('hola'));             // 'aloh'
    console.log("isPalindrome('reconocer') =", isPalindrome('reconocer')); // true
    console.log("wordCount('hola mundo') =", wordCount('hola mundo'));     // 2

    // Demostraciones adicionales
    console.log("isPalindrome('Anita lava la tina') =", isPalindrome('Anita lava la tina')); // true
    console.log("wordCount('  con   espacios  extra  ') =", wordCount('  con   espacios  extra  ')); // 4
    console.log("wordCount('') =", wordCount('')); // 0
}

module.exports = { reverse, isPalindrome, wordCount };
