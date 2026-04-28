# TPO 2 - Testing de Aplicaciones

Este proyecto contiene la resolución de las actividades planteadas para el TPO 2.

## Funcionalidad: Sistema de Descuentos
Se ha desarrollado un sistema simple que permite aplicar códigos de descuento a un monto de compra.

### Escenario de Prueba (Contexto)
Un cliente se encuentra en el checkout de una tienda online e ingresa un código de descuento para reducir el total de su compra. El sistema debe validar que el monto sea positivo y que el código de descuento sea válido.

### Casos de Prueba Definidos
1.  **Caso Exitoso:** Aplicar un código de descuento válido ("PROMO10") a un monto positivo ($100.0).
    *   **Resultado esperado:** El monto final debe ser $90.0 (10% de descuento).
2.  **Caso de Error:** Intentar aplicar un descuento a un monto negativo (-$50.0).
    *   **Resultado esperado:** El sistema debe lanzar un `ValueError` con el mensaje "Amount cannot be negative".
3.  **Caso Borde (Edge Case):** Aplicar un código que otorga el 100% de descuento ("TOTAL100") a un monto positivo.
    *   **Resultado esperado:** El monto final debe ser $0.0.

---
