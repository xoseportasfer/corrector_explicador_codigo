 ## 📋 Acta de Reunión

**Fecha:** No especificada
**Duración:** No especificada
**Modalidad:** Remota

## 👥 Asistentes
- Equipo de desarrollo
- Equipo de operaciones
- Equipo de seguridad

## 🎯 Objetivo de la reunión
Resolución de problemas en entorno PRE y mejoras en seguridad.

## 📌 Temas tratados
1. Problemas intermitentes de login en entorno PRE
2. Configuración de clientes OAuth2 en RHSSO
3. Posible conflicto con cambio reciente en balanceador F5
4. Timeout elevado en autenticación SAML con aplicaciones legacy
5. Aumento de errores 401 y 403 en logs
6. Revisar sincronización LDAP con Active Directory
7. Algunos roles no se están propagando correctamente a microservicios
8. Token JWT aparentemente expira antes de lo esperado en ciertos flujos
9. Pendiente validar configuración de realm exportado desde DEV
10. Se comentó posible problema de reloj/desfase NTP entre nodos
11. Nodo RHSSO-02 mostró alto consumo de memoria durante la mañana
12. Reinicio temporal solucionó incidencias parcialmente
13. Revisar políticas de sesión y tiempo de inactividad
14. Aplicación móvil falla en refresh token después de 30 minutos
15. Se propuso habilitar logs DEBUG temporalmente en autenticación
16. Hay dudas sobre compatibilidad de versión Keycloak/RHSSO tras parche reciente
17. Pendiente confirmar certificados SSL renovados correctamente
18. Equipo de seguridad solicita revisar algoritmos de firma configurados
19. Revisar mappers de atributos para usuarios federados
20. Posible impacto en integración con Spring Security OAuth
21. Se mencionó revisar cachés distribuidas Infinispan
22. Usuarios internos no reproducen todos los errores reportados por clientes externos
23. Validar reglas CORS en gateway API
24. Acción pendiente: preparar informe técnico antes del viernes
25. Próxima reunión de seguimiento el martes a las 10:00

## ✅ Decisiones tomadas
1. Revisar configuración de clientes OAuth2 en RHSSO después del último despliegue.
2. Validar sincronización LDAP con Active Directory.
3. Reiniciar temporalmente nodo RHSSO-02 si se repite el alto consumo de memoria.
4. Revisar políticas de sesión y tiempo de inactividad.
5. Habilitar logs DEBUG temporalmente en autenticación.
6. Preparar informe técnico antes del viernes.
7. Programar reunión de seguimiento el martes a las 10:00.

## 📋 Tareas asignadas
| Tarea | Responsable | Fecha límite | Prioridad |
|---|---|---|---|
| Revisar configuración de clientes OAuth2 en RHSSO | Equipo de desarrollo | No especificada | Alta |
| Validar sincronización LDAP con Active Directory | Equipo de operaciones | No especificada | Alta |
| Reiniciar temporalmente nodo RHSSO-02 si se repite el alto consumo de memoria | Equipo de operaciones | No especificada | Media |
| Revisar políticas de sesión y tiempo de inactividad | Equipo de seguridad | No especificada | Alta |
| Habilitar logs DEBUG temporalmente en autenticación | Equipo de desarrollo | No especificada | Alta |
| Preparar informe técnico antes del viernes | Equipo de desarrollo | 4 de abril (viernes) | Alta |
| Programar reunión de seguimiento el martes a las 10:00 | Equipo de coordinación | 5 de abril (martes) | Baja |

## ⚠️ Puntos sin resolver
- Posible problema de reloj/desfase NTP entre nodos.
- Hay dudas sobre compatibilidad de versión Keycloak/RHSSO tras parche reciente.
- Pendiente confirmar certificados SSL renovados correctamente.
- Equipo de seguridad solicita revisar algoritmos de firma configurados.
- Revisar mappers de atributos para usuarios federados.
- Posible impacto en integración con Spring Security OAuth.
- Se mencionó revisar cachés distribuidas Infinispan.
- Usuarios internos no reproducen todos los errores reportados por clientes externos.
- Validar reglas CORS en gateway API.

## 🚀 Próximos pasos
1. Revisar configuración de clientes OAuth2 en RHSSO (Equipo de desarrollo).
2. Validar sincronización LDAP con Active Directory (Equipo de operaciones).
3. Reiniciar temporalmente nodo RHSSO-02 si se repite el alto consumo de memoria (Equipo de operaciones).
4. Revisar políticas de sesión y tiempo de inactividad (Equipo de seguridad).
5. Habilitar logs DEBUG temporalmente en autenticación (Equipo de desarrollo).
6. Preparar informe técnico antes del viernes (Equipo de desarrollo).
7. Programar reunión de seguimiento el martes a las 10:00 (Equipo de coordinación).

## 📅 Próxima reunión
Fecha: 5 de abril (martes) a las 10:00
Objetivo: Reunión de seguimiento.