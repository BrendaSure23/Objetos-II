# 🏦 Sistema Bancario: Versión con Polimorfismo y Herencia

Esta implementación utiliza el poder de la Herencia y el Polimorfismo para crear un sistema de cuentas bancarias eficiente y con **mínima duplicación de código**.

---

## Principio Clave: Reutilización con `super()`

En este enfoque, la lógica central de las transacciones (la suma/resta del saldo y los mensajes básicos) reside en la clase base.

### Clase Base: `CuentaBancaria`
* **No es abstracta.** Es una clase completamente funcional que define los métodos `depositar()` y `extraer()`.
* Implementa la lógica común: validación de monto y actualización del saldo (`self._saldo`).

### Clases Hijas: `CuentaAhorro` y `CuentaCorriente`
* **Polimorfismo:** Las clases hijas sobrescriben (`override`) los métodos `depositar()` y `extraer()` para agregar su lógica específica (intereses, límites).
* **Uso de `super()`:** Después de aplicar su lógica particular (ej., chequear el límite de extracción o calcular el interés), llaman a los métodos de la clase padre con **`super().depositar(monto)`** o **`super().extraer(monto)`**.

### Ventaja
La gran ventaja es que **se evita repetir código** para la operación central de actualizar el saldo, lo que resulta en un código más limpio y fácil de mantener.
