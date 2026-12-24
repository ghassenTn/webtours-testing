# TestSprite AI Testing Report (MCP)

---

## 1️⃣ Document Metadata
- **Project Name:** webtours-testing (Web Tours)
- **Date:** 2026-12-24
- **Prepared by:** TestSprite AI Team (exécution) — analyse complétée par l'étudiant (Ghassen Saidi)
- **Mode:** Frontend / Codebase — serveur local tunnelisé (http://localhost:1080/WebTours/index.htm), mode production
- **Plan source:** testsprite_frontend_test_plan.json (26 cas), PRD : PRD_WebTours.md

---

## 2️⃣ Requirement Validation Summary

### Requirement: Accueil et navigation
- **Description:** Page d'accueil, frames de navigation et accès au formulaire d'inscription.

#### Test TC019 Open the welcome page with the login form
- **Test Code:** [code_file](./TC019_Open_the_welcome_page_with_the_login_form.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100788490474//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIKUGYG6RL%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082629Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEIv%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIDLSCl1oySP12It8hGqPtVut1bZpMCtYuFcsCbqkRWgDAiEAwFRKV2fByLHQxwlBigYhtnqMhY9CoBoHfa64OOcAYa4qigQIVBAAGgw2NTQ2NTQ0MjUxMDQiDFY7NLQcX8MvkysVlirnA%2F67524W%2BAx0M2TpIhyi1jjV08IONNl2DzVWE7rsMcAgfred0J9qX7Vj3c%2FG3Xnx3LX%2B5ax8lfqLv6iXcPVbTEcn4%2BmeVfer33FTXwHD4BtcRcJoaaV%2BXAHiJuFGVjbcTxX1zbFwijS0%2FAcZ9vhG0O3Z13UzqzE2Ss6rj7uU2lVleme3ravRah1PjSNIvzth%2BoQK705kqUWVV7t0QZY5WUWzpR5up3X3nht1bwZFBtP6HLxIL9La2YjmiRzjzb39zE4xd1NqlquLyS81gEfdrXN%2FEXRlWUV88sUNgJ9cWuN6cg0pOq0oWEYbBhgKmzLmBMoXtY405ZwGKTD1wCg5zij7MQ3iRDO%2BZXFUEiGCbZcTT0iqP5KAOKpmMSlqc5NS6xYdTr6dcY5GLL5TSp0fRfda9SdnyDnk6P7756FWVee2Q3VHPI7d1rgF4PqInGsihi3frhGe1SqYfmOZWKIytVDVXCbH3m%2B1fgaswESzmUI0OE6yp2zkkst064lsySbAQVFzTlZxoqbwzFieKuFxnOP0a4vHXWVYbMLjBjND8pCkuUQUwL3XXgWPRtiZE1PDWK9WQD5j0b26PG1KN%2FaIQdF98tLZUzkq2Bd2Hu%2FruZm1%2FDmFKznZ%2FLfQLsxFXyDd9PmMlW3fcwUwwImy2QY6lgGsG008%2BHE%2Baw1xi9rvPDTADvsDyKB7cSJu%2FsjoZbjHih2ise%2BPxq1u5MWhw1OvXF9ZpWGuFrqJVLm3wwA7ye0KMO4SdnJGQsUUU3s%2Bmz1M0nxj4tLsfU6r3OdThvn%2F89hoPikaEeKOeGdI4xCdACiXCdN7JXTK1I%2BrKfl%2BIcwK5fTQNvdWKc9Onc9rsrnr2ZPl43sP0Zw%3D&X-Amz-Signature=56a42ac733d8ed8e0e251884fac50ea81aea6a9c82906f496d9711cf3a2a304f&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Page d'accueil avec formulaire de connexion affichée comme attendu.

---

#### Test TC013 Start account registration from the home page
- **Test Code:** [code_file](./TC013_Start_account_registration_from_the_home_page.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/179810079251335//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIAXJHPUUR%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082633Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEJD%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIQDL2QS2sLtlH6loUGmfIsJ6GskK046PtIsZuUxwXC3FPgIgDOBnBzW1H0fCJ5wjkKkRbho39SD%2B%2Bph7b8KXw97JGMoqigQIWRAAGgw2NTQ2NTQ0MjUxMDQiDKUbhof0yjkfAdVXpirnA6kycZZg5b1H5RE%2B2HGxv3%2FK2MbdormAZMsAdL2RkmF0mpehV7r7FIalXozy32uU0G3hIr2t%2Bp5sLtBUlCX3CE887l6XUPYFDLM7c5GbR0lDJYE41%2FfnmLNEoeoguzEcieBCZg8jFNOB9KsetCd9unJ7V3AN1ASUv3E0FAB5BHuUgsQ9mdrM1srFaKc2c5Vy4RenTCBfbh8ml17gCA0B8cGkYZEUiHgR2Qwqz8NEJnWGFzvA3scj9GijZ0Wd10wc7zXEX%2BgGqtggVC%2FJBCbxlFG8gtIdKfklo5hmHFxA0Ox15GcHTm%2Fg%2FO60nRLQm1LaKhQ3E5azPcBtABeFFXcnY2%2B3Ai6zOwqbR%2FJ0ayAiHPxwzaAc2Y8C1aPXytPn%2FbHshjyKexqeafgOkf%2B8VZU2fia5lQEc7GwfwibTlqOEm9hZN8a%2F%2BN8%2F2f84LPOvyTDbfZ81NVXh9U8okSoVM4lVVg%2F5uG1oJJ4oH2XNClCGBQDExFnG907edoESv7fZ%2B81cRc3jfka8JskeNbMUS2xODz%2FYh%2Fj6Q%2FGjKRchymVYkEe5EuejRQxg%2Bw95UqvNzsDSUIxpEbnYOziaKAUqAwgA0rtnjhWcYp9Ok0CRoo%2FtOi%2FPQ4vyHmk4B9vpRCmQSK4uSgci6Si25zIwrqGz2QY6lgEHcZ%2Ftq47DdBIVmhra7qTMfJWL8CYPb2OiwzzxneQ1YGYjVcpg8h4AH3vfMzi%2BbDiluKytERuIXKJPEjHoT62lH%2F6vHm7C%2B7nuQa4WO48lP1wHkFX%2F9caAUFQw5FhNO0HxgQ8dPJtVW2zP4I4DHPWzg3oljv2Ist8nP3BBgP%2BAqvBm73n8KtyvVbwtvDHKoM2DG1djGso%3D&X-Amz-Signature=da5942e7bd598ea605e67c3f0f4c6138e787fbe72ac2e83decee86cb1080fa2a&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Le lien d'inscription depuis l'accueil ouvre bien le formulaire Customer Profile.

---

### Requirement: Inscription
- **Description:** Création de compte, validation du username et des mots de passe.

#### Test TC002 Create a new account and enter the connected session
- **Test Code:** [code_file](./TC002_Create_a_new_account_and_enter_the_connected_session.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/179810084147445//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIKUGYG6RL%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082723Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEIv%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIDLSCl1oySP12It8hGqPtVut1bZpMCtYuFcsCbqkRWgDAiEAwFRKV2fByLHQxwlBigYhtnqMhY9CoBoHfa64OOcAYa4qigQIVBAAGgw2NTQ2NTQ0MjUxMDQiDFY7NLQcX8MvkysVlirnA%2F67524W%2BAx0M2TpIhyi1jjV08IONNl2DzVWE7rsMcAgfred0J9qX7Vj3c%2FG3Xnx3LX%2B5ax8lfqLv6iXcPVbTEcn4%2BmeVfer33FTXwHD4BtcRcJoaaV%2BXAHiJuFGVjbcTxX1zbFwijS0%2FAcZ9vhG0O3Z13UzqzE2Ss6rj7uU2lVleme3ravRah1PjSNIvzth%2BoQK705kqUWVV7t0QZY5WUWzpR5up3X3nht1bwZFBtP6HLxIL9La2YjmiRzjzb39zE4xd1NqlquLyS81gEfdrXN%2FEXRlWUV88sUNgJ9cWuN6cg0pOq0oWEYbBhgKmzLmBMoXtY405ZwGKTD1wCg5zij7MQ3iRDO%2BZXFUEiGCbZcTT0iqP5KAOKpmMSlqc5NS6xYdTr6dcY5GLL5TSp0fRfda9SdnyDnk6P7756FWVee2Q3VHPI7d1rgF4PqInGsihi3frhGe1SqYfmOZWKIytVDVXCbH3m%2B1fgaswESzmUI0OE6yp2zkkst064lsySbAQVFzTlZxoqbwzFieKuFxnOP0a4vHXWVYbMLjBjND8pCkuUQUwL3XXgWPRtiZE1PDWK9WQD5j0b26PG1KN%2FaIQdF98tLZUzkq2Bd2Hu%2FruZm1%2FDmFKznZ%2FLfQLsxFXyDd9PmMlW3fcwUwwImy2QY6lgGsG008%2BHE%2Baw1xi9rvPDTADvsDyKB7cSJu%2FsjoZbjHih2ise%2BPxq1u5MWhw1OvXF9ZpWGuFrqJVLm3wwA7ye0KMO4SdnJGQsUUU3s%2Bmz1M0nxj4tLsfU6r3OdThvn%2F89hoPikaEeKOeGdI4xCdACiXCdN7JXTK1I%2BrKfl%2BIcwK5fTQNvdWKc9Onc9rsrnr2ZPl43sP0Zw%3D&X-Amz-Signature=79f597857faed2ecf1a4f08a6d5c48c4c9db877fe7027ac03e4788a94bb41f78&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Création d'un compte neuve puis entrée en session connectée conformes (page personnalisée + menu).

---

#### Test TC004 Create a new account and enter the personalized session
- **Test Code:** [code_file](./TC004_Create_a_new_account_and_enter_the_personalized_session.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100863556444//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIAXJHPUUR%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082745Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEJD%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIQDL2QS2sLtlH6loUGmfIsJ6GskK046PtIsZuUxwXC3FPgIgDOBnBzW1H0fCJ5wjkKkRbho39SD%2B%2Bph7b8KXw97JGMoqigQIWRAAGgw2NTQ2NTQ0MjUxMDQiDKUbhof0yjkfAdVXpirnA6kycZZg5b1H5RE%2B2HGxv3%2FK2MbdormAZMsAdL2RkmF0mpehV7r7FIalXozy32uU0G3hIr2t%2Bp5sLtBUlCX3CE887l6XUPYFDLM7c5GbR0lDJYE41%2FfnmLNEoeoguzEcieBCZg8jFNOB9KsetCd9unJ7V3AN1ASUv3E0FAB5BHuUgsQ9mdrM1srFaKc2c5Vy4RenTCBfbh8ml17gCA0B8cGkYZEUiHgR2Qwqz8NEJnWGFzvA3scj9GijZ0Wd10wc7zXEX%2BgGqtggVC%2FJBCbxlFG8gtIdKfklo5hmHFxA0Ox15GcHTm%2Fg%2FO60nRLQm1LaKhQ3E5azPcBtABeFFXcnY2%2B3Ai6zOwqbR%2FJ0ayAiHPxwzaAc2Y8C1aPXytPn%2FbHshjyKexqeafgOkf%2B8VZU2fia5lQEc7GwfwibTlqOEm9hZN8a%2F%2BN8%2F2f84LPOvyTDbfZ81NVXh9U8okSoVM4lVVg%2F5uG1oJJ4oH2XNClCGBQDExFnG907edoESv7fZ%2B81cRc3jfka8JskeNbMUS2xODz%2FYh%2Fj6Q%2FGjKRchymVYkEe5EuejRQxg%2Bw95UqvNzsDSUIxpEbnYOziaKAUqAwgA0rtnjhWcYp9Ok0CRoo%2FtOi%2FPQ4vyHmk4B9vpRCmQSK4uSgci6Si25zIwrqGz2QY6lgEHcZ%2Ftq47DdBIVmhra7qTMfJWL8CYPb2OiwzzxneQ1YGYjVcpg8h4AH3vfMzi%2BbDiluKytERuIXKJPEjHoT62lH%2F6vHm7C%2B7nuQa4WO48lP1wHkFX%2F9caAUFQw5FhNO0HxgQ8dPJtVW2zP4I4DHPWzg3oljv2Ist8nP3BBgP%2BAqvBm73n8KtyvVbwtvDHKoM2DG1djGso%3D&X-Amz-Signature=267f92633f5972c7e5a2e47038e771b70daa047acb101c8e98e05d3e30620be4&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Inscription puis session personnalisée conformes, cohérent avec TC002.

---

#### Test TC017 Reject registration when the username is already taken
- **Test Code:** [code_file](./TC017_Reject_registration_when_the_username_is_already_taken.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100828220584//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIAXJHPUUR%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082710Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEJD%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIQDL2QS2sLtlH6loUGmfIsJ6GskK046PtIsZuUxwXC3FPgIgDOBnBzW1H0fCJ5wjkKkRbho39SD%2B%2Bph7b8KXw97JGMoqigQIWRAAGgw2NTQ2NTQ0MjUxMDQiDKUbhof0yjkfAdVXpirnA6kycZZg5b1H5RE%2B2HGxv3%2FK2MbdormAZMsAdL2RkmF0mpehV7r7FIalXozy32uU0G3hIr2t%2Bp5sLtBUlCX3CE887l6XUPYFDLM7c5GbR0lDJYE41%2FfnmLNEoeoguzEcieBCZg8jFNOB9KsetCd9unJ7V3AN1ASUv3E0FAB5BHuUgsQ9mdrM1srFaKc2c5Vy4RenTCBfbh8ml17gCA0B8cGkYZEUiHgR2Qwqz8NEJnWGFzvA3scj9GijZ0Wd10wc7zXEX%2BgGqtggVC%2FJBCbxlFG8gtIdKfklo5hmHFxA0Ox15GcHTm%2Fg%2FO60nRLQm1LaKhQ3E5azPcBtABeFFXcnY2%2B3Ai6zOwqbR%2FJ0ayAiHPxwzaAc2Y8C1aPXytPn%2FbHshjyKexqeafgOkf%2B8VZU2fia5lQEc7GwfwibTlqOEm9hZN8a%2F%2BN8%2F2f84LPOvyTDbfZ81NVXh9U8okSoVM4lVVg%2F5uG1oJJ4oH2XNClCGBQDExFnG907edoESv7fZ%2B81cRc3jfka8JskeNbMUS2xODz%2FYh%2Fj6Q%2FGjKRchymVYkEe5EuejRQxg%2Bw95UqvNzsDSUIxpEbnYOziaKAUqAwgA0rtnjhWcYp9Ok0CRoo%2FtOi%2FPQ4vyHmk4B9vpRCmQSK4uSgci6Si25zIwrqGz2QY6lgEHcZ%2Ftq47DdBIVmhra7qTMfJWL8CYPb2OiwzzxneQ1YGYjVcpg8h4AH3vfMzi%2BbDiluKytERuIXKJPEjHoT62lH%2F6vHm7C%2B7nuQa4WO48lP1wHkFX%2F9caAUFQw5FhNO0HxgQ8dPJtVW2zP4I4DHPWzg3oljv2Ist8nP3BBgP%2BAqvBm73n8KtyvVbwtvDHKoM2DG1djGso%3D&X-Amz-Signature=91d33edd509b2754743c33788989c60512abad7f7c72421c54309b8ec25b6692&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Inscription avec username déjà pris rejetée, conforme à TC-ET-04 de la suite principale.

---

#### Test TC021 Create a registration with validation errors
- **Test Code:** [code_file](./TC021_Create_a_registration_with_validation_errors.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/179810082635785//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIAXJHPUUR%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082706Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEJD%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIQDL2QS2sLtlH6loUGmfIsJ6GskK046PtIsZuUxwXC3FPgIgDOBnBzW1H0fCJ5wjkKkRbho39SD%2B%2Bph7b8KXw97JGMoqigQIWRAAGgw2NTQ2NTQ0MjUxMDQiDKUbhof0yjkfAdVXpirnA6kycZZg5b1H5RE%2B2HGxv3%2FK2MbdormAZMsAdL2RkmF0mpehV7r7FIalXozy32uU0G3hIr2t%2Bp5sLtBUlCX3CE887l6XUPYFDLM7c5GbR0lDJYE41%2FfnmLNEoeoguzEcieBCZg8jFNOB9KsetCd9unJ7V3AN1ASUv3E0FAB5BHuUgsQ9mdrM1srFaKc2c5Vy4RenTCBfbh8ml17gCA0B8cGkYZEUiHgR2Qwqz8NEJnWGFzvA3scj9GijZ0Wd10wc7zXEX%2BgGqtggVC%2FJBCbxlFG8gtIdKfklo5hmHFxA0Ox15GcHTm%2Fg%2FO60nRLQm1LaKhQ3E5azPcBtABeFFXcnY2%2B3Ai6zOwqbR%2FJ0ayAiHPxwzaAc2Y8C1aPXytPn%2FbHshjyKexqeafgOkf%2B8VZU2fia5lQEc7GwfwibTlqOEm9hZN8a%2F%2BN8%2F2f84LPOvyTDbfZ81NVXh9U8okSoVM4lVVg%2F5uG1oJJ4oH2XNClCGBQDExFnG907edoESv7fZ%2B81cRc3jfka8JskeNbMUS2xODz%2FYh%2Fj6Q%2FGjKRchymVYkEe5EuejRQxg%2Bw95UqvNzsDSUIxpEbnYOziaKAUqAwgA0rtnjhWcYp9Ok0CRoo%2FtOi%2FPQ4vyHmk4B9vpRCmQSK4uSgci6Si25zIwrqGz2QY6lgEHcZ%2Ftq47DdBIVmhra7qTMfJWL8CYPb2OiwzzxneQ1YGYjVcpg8h4AH3vfMzi%2BbDiluKytERuIXKJPEjHoT62lH%2F6vHm7C%2B7nuQa4WO48lP1wHkFX%2F9caAUFQw5FhNO0HxgQ8dPJtVW2zP4I4DHPWzg3oljv2Ist8nP3BBgP%2BAqvBm73n8KtyvVbwtvDHKoM2DG1djGso%3D&X-Amz-Signature=7ecaf466bc1ae1a500d49b788381e6c91a023cb31ff687c7416aeba81d57bedd&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Création de compte avec erreurs de validation rejetée, conforme aux attentes du PRD.

---

#### Test TC022 Reject registration when passwords do not match
- **Test Code:** [code_file](./TC022_Reject_registration_when_passwords_do_not_match.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/179810084889178//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIKUGYG6RL%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082729Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEIv%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIDLSCl1oySP12It8hGqPtVut1bZpMCtYuFcsCbqkRWgDAiEAwFRKV2fByLHQxwlBigYhtnqMhY9CoBoHfa64OOcAYa4qigQIVBAAGgw2NTQ2NTQ0MjUxMDQiDFY7NLQcX8MvkysVlirnA%2F67524W%2BAx0M2TpIhyi1jjV08IONNl2DzVWE7rsMcAgfred0J9qX7Vj3c%2FG3Xnx3LX%2B5ax8lfqLv6iXcPVbTEcn4%2BmeVfer33FTXwHD4BtcRcJoaaV%2BXAHiJuFGVjbcTxX1zbFwijS0%2FAcZ9vhG0O3Z13UzqzE2Ss6rj7uU2lVleme3ravRah1PjSNIvzth%2BoQK705kqUWVV7t0QZY5WUWzpR5up3X3nht1bwZFBtP6HLxIL9La2YjmiRzjzb39zE4xd1NqlquLyS81gEfdrXN%2FEXRlWUV88sUNgJ9cWuN6cg0pOq0oWEYbBhgKmzLmBMoXtY405ZwGKTD1wCg5zij7MQ3iRDO%2BZXFUEiGCbZcTT0iqP5KAOKpmMSlqc5NS6xYdTr6dcY5GLL5TSp0fRfda9SdnyDnk6P7756FWVee2Q3VHPI7d1rgF4PqInGsihi3frhGe1SqYfmOZWKIytVDVXCbH3m%2B1fgaswESzmUI0OE6yp2zkkst064lsySbAQVFzTlZxoqbwzFieKuFxnOP0a4vHXWVYbMLjBjND8pCkuUQUwL3XXgWPRtiZE1PDWK9WQD5j0b26PG1KN%2FaIQdF98tLZUzkq2Bd2Hu%2FruZm1%2FDmFKznZ%2FLfQLsxFXyDd9PmMlW3fcwUwwImy2QY6lgGsG008%2BHE%2Baw1xi9rvPDTADvsDyKB7cSJu%2FsjoZbjHih2ise%2BPxq1u5MWhw1OvXF9ZpWGuFrqJVLm3wwA7ye0KMO4SdnJGQsUUU3s%2Bmz1M0nxj4tLsfU6r3OdThvn%2F89hoPikaEeKOeGdI4xCdACiXCdN7JXTK1I%2BrKfl%2BIcwK5fTQNvdWKc9Onc9rsrnr2ZPl43sP0Zw%3D&X-Amz-Signature=560620087eadb86053596607d6b2788a3edd7557a80ff8a1444a21d1c22f147f&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Mots de passe non concordants rejetés à l'inscription (TC-ET-03 de la suite principale).

---

#### Test TC023 Reject registration when the username format is invalid
- **Test Code:** [code_file](./TC023_Reject_registration_when_the_username_format_is_invalid.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100821354079//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIKUGYG6RL%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082703Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEIv%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIDLSCl1oySP12It8hGqPtVut1bZpMCtYuFcsCbqkRWgDAiEAwFRKV2fByLHQxwlBigYhtnqMhY9CoBoHfa64OOcAYa4qigQIVBAAGgw2NTQ2NTQ0MjUxMDQiDFY7NLQcX8MvkysVlirnA%2F67524W%2BAx0M2TpIhyi1jjV08IONNl2DzVWE7rsMcAgfred0J9qX7Vj3c%2FG3Xnx3LX%2B5ax8lfqLv6iXcPVbTEcn4%2BmeVfer33FTXwHD4BtcRcJoaaV%2BXAHiJuFGVjbcTxX1zbFwijS0%2FAcZ9vhG0O3Z13UzqzE2Ss6rj7uU2lVleme3ravRah1PjSNIvzth%2BoQK705kqUWVV7t0QZY5WUWzpR5up3X3nht1bwZFBtP6HLxIL9La2YjmiRzjzb39zE4xd1NqlquLyS81gEfdrXN%2FEXRlWUV88sUNgJ9cWuN6cg0pOq0oWEYbBhgKmzLmBMoXtY405ZwGKTD1wCg5zij7MQ3iRDO%2BZXFUEiGCbZcTT0iqP5KAOKpmMSlqc5NS6xYdTr6dcY5GLL5TSp0fRfda9SdnyDnk6P7756FWVee2Q3VHPI7d1rgF4PqInGsihi3frhGe1SqYfmOZWKIytVDVXCbH3m%2B1fgaswESzmUI0OE6yp2zkkst064lsySbAQVFzTlZxoqbwzFieKuFxnOP0a4vHXWVYbMLjBjND8pCkuUQUwL3XXgWPRtiZE1PDWK9WQD5j0b26PG1KN%2FaIQdF98tLZUzkq2Bd2Hu%2FruZm1%2FDmFKznZ%2FLfQLsxFXyDd9PmMlW3fcwUwwImy2QY6lgGsG008%2BHE%2Baw1xi9rvPDTADvsDyKB7cSJu%2FsjoZbjHih2ise%2BPxq1u5MWhw1OvXF9ZpWGuFrqJVLm3wwA7ye0KMO4SdnJGQsUUU3s%2Bmz1M0nxj4tLsfU6r3OdThvn%2F89hoPikaEeKOeGdI4xCdACiXCdN7JXTK1I%2BrKfl%2BIcwK5fTQNvdWKc9Onc9rsrnr2ZPl43sP0Zw%3D&X-Amz-Signature=9736a880723a4f33df3acbca68e08d9e3b61ac2366b7781dee19be1f58d5e586&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Username de format invalide rejeté (caractères non alphanumériques), conforme à TC-ET-04.

---

### Requirement: Connexion et déconnexion
- **Description:** Authentification par la barre de navigation, session connectée et sign off.

#### Test TC005 Sign in from the navigation bar and reach the connected menu
- **Test Code:** [code_file](./TC005_Sign_in_from_the_navigation_bar_and_reach_the_connected_menu.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100805012649//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIKUGYG6RL%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082646Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEIv%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIDLSCl1oySP12It8hGqPtVut1bZpMCtYuFcsCbqkRWgDAiEAwFRKV2fByLHQxwlBigYhtnqMhY9CoBoHfa64OOcAYa4qigQIVBAAGgw2NTQ2NTQ0MjUxMDQiDFY7NLQcX8MvkysVlirnA%2F67524W%2BAx0M2TpIhyi1jjV08IONNl2DzVWE7rsMcAgfred0J9qX7Vj3c%2FG3Xnx3LX%2B5ax8lfqLv6iXcPVbTEcn4%2BmeVfer33FTXwHD4BtcRcJoaaV%2BXAHiJuFGVjbcTxX1zbFwijS0%2FAcZ9vhG0O3Z13UzqzE2Ss6rj7uU2lVleme3ravRah1PjSNIvzth%2BoQK705kqUWVV7t0QZY5WUWzpR5up3X3nht1bwZFBtP6HLxIL9La2YjmiRzjzb39zE4xd1NqlquLyS81gEfdrXN%2FEXRlWUV88sUNgJ9cWuN6cg0pOq0oWEYbBhgKmzLmBMoXtY405ZwGKTD1wCg5zij7MQ3iRDO%2BZXFUEiGCbZcTT0iqP5KAOKpmMSlqc5NS6xYdTr6dcY5GLL5TSp0fRfda9SdnyDnk6P7756FWVee2Q3VHPI7d1rgF4PqInGsihi3frhGe1SqYfmOZWKIytVDVXCbH3m%2B1fgaswESzmUI0OE6yp2zkkst064lsySbAQVFzTlZxoqbwzFieKuFxnOP0a4vHXWVYbMLjBjND8pCkuUQUwL3XXgWPRtiZE1PDWK9WQD5j0b26PG1KN%2FaIQdF98tLZUzkq2Bd2Hu%2FruZm1%2FDmFKznZ%2FLfQLsxFXyDd9PmMlW3fcwUwwImy2QY6lgGsG008%2BHE%2Baw1xi9rvPDTADvsDyKB7cSJu%2FsjoZbjHih2ise%2BPxq1u5MWhw1OvXF9ZpWGuFrqJVLm3wwA7ye0KMO4SdnJGQsUUU3s%2Bmz1M0nxj4tLsfU6r3OdThvn%2F89hoPikaEeKOeGdI4xCdACiXCdN7JXTK1I%2BrKfl%2BIcwK5fTQNvdWKc9Onc9rsrnr2ZPl43sP0Zw%3D&X-Amz-Signature=a49fae02dbb42b306c11ffd4383a4a40019067a607849bdc92dabd9d402d63b1&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Connexion depuis la barre de navigation et menu connecté atteints comme attendu.

---

#### Test TC012 Retain connected session navigation after sign-in
- **Test Code:** [code_file](./TC012_Retain_connected_session_navigation_after_sign_in.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100801313816//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIAXJHPUUR%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082643Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEJD%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIQDL2QS2sLtlH6loUGmfIsJ6GskK046PtIsZuUxwXC3FPgIgDOBnBzW1H0fCJ5wjkKkRbho39SD%2B%2Bph7b8KXw97JGMoqigQIWRAAGgw2NTQ2NTQ0MjUxMDQiDKUbhof0yjkfAdVXpirnA6kycZZg5b1H5RE%2B2HGxv3%2FK2MbdormAZMsAdL2RkmF0mpehV7r7FIalXozy32uU0G3hIr2t%2Bp5sLtBUlCX3CE887l6XUPYFDLM7c5GbR0lDJYE41%2FfnmLNEoeoguzEcieBCZg8jFNOB9KsetCd9unJ7V3AN1ASUv3E0FAB5BHuUgsQ9mdrM1srFaKc2c5Vy4RenTCBfbh8ml17gCA0B8cGkYZEUiHgR2Qwqz8NEJnWGFzvA3scj9GijZ0Wd10wc7zXEX%2BgGqtggVC%2FJBCbxlFG8gtIdKfklo5hmHFxA0Ox15GcHTm%2Fg%2FO60nRLQm1LaKhQ3E5azPcBtABeFFXcnY2%2B3Ai6zOwqbR%2FJ0ayAiHPxwzaAc2Y8C1aPXytPn%2FbHshjyKexqeafgOkf%2B8VZU2fia5lQEc7GwfwibTlqOEm9hZN8a%2F%2BN8%2F2f84LPOvyTDbfZ81NVXh9U8okSoVM4lVVg%2F5uG1oJJ4oH2XNClCGBQDExFnG907edoESv7fZ%2B81cRc3jfka8JskeNbMUS2xODz%2FYh%2Fj6Q%2FGjKRchymVYkEe5EuejRQxg%2Bw95UqvNzsDSUIxpEbnYOziaKAUqAwgA0rtnjhWcYp9Ok0CRoo%2FtOi%2FPQ4vyHmk4B9vpRCmQSK4uSgci6Si25zIwrqGz2QY6lgEHcZ%2Ftq47DdBIVmhra7qTMfJWL8CYPb2OiwzzxneQ1YGYjVcpg8h4AH3vfMzi%2BbDiluKytERuIXKJPEjHoT62lH%2F6vHm7C%2B7nuQa4WO48lP1wHkFX%2F9caAUFQw5FhNO0HxgQ8dPJtVW2zP4I4DHPWzg3oljv2Ist8nP3BBgP%2BAqvBm73n8KtyvVbwtvDHKoM2DG1djGso%3D&X-Amz-Signature=24677f812d6ef51a991c271db30d6b03a3bc3f8a74b5a8772f6e45f3c0f8b9d2&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Navigation connectée conservée après connexion, conforme.

---

#### Test TC024 Reject sign in with an incorrect password
- **Test Code:** [code_file](./TC024_Reject_sign_in_with_an_incorrect_password.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100809748769//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIKUGYG6RL%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082650Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEIv%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIDLSCl1oySP12It8hGqPtVut1bZpMCtYuFcsCbqkRWgDAiEAwFRKV2fByLHQxwlBigYhtnqMhY9CoBoHfa64OOcAYa4qigQIVBAAGgw2NTQ2NTQ0MjUxMDQiDFY7NLQcX8MvkysVlirnA%2F67524W%2BAx0M2TpIhyi1jjV08IONNl2DzVWE7rsMcAgfred0J9qX7Vj3c%2FG3Xnx3LX%2B5ax8lfqLv6iXcPVbTEcn4%2BmeVfer33FTXwHD4BtcRcJoaaV%2BXAHiJuFGVjbcTxX1zbFwijS0%2FAcZ9vhG0O3Z13UzqzE2Ss6rj7uU2lVleme3ravRah1PjSNIvzth%2BoQK705kqUWVV7t0QZY5WUWzpR5up3X3nht1bwZFBtP6HLxIL9La2YjmiRzjzb39zE4xd1NqlquLyS81gEfdrXN%2FEXRlWUV88sUNgJ9cWuN6cg0pOq0oWEYbBhgKmzLmBMoXtY405ZwGKTD1wCg5zij7MQ3iRDO%2BZXFUEiGCbZcTT0iqP5KAOKpmMSlqc5NS6xYdTr6dcY5GLL5TSp0fRfda9SdnyDnk6P7756FWVee2Q3VHPI7d1rgF4PqInGsihi3frhGe1SqYfmOZWKIytVDVXCbH3m%2B1fgaswESzmUI0OE6yp2zkkst064lsySbAQVFzTlZxoqbwzFieKuFxnOP0a4vHXWVYbMLjBjND8pCkuUQUwL3XXgWPRtiZE1PDWK9WQD5j0b26PG1KN%2FaIQdF98tLZUzkq2Bd2Hu%2FruZm1%2FDmFKznZ%2FLfQLsxFXyDd9PmMlW3fcwUwwImy2QY6lgGsG008%2BHE%2Baw1xi9rvPDTADvsDyKB7cSJu%2FsjoZbjHih2ise%2BPxq1u5MWhw1OvXF9ZpWGuFrqJVLm3wwA7ye0KMO4SdnJGQsUUU3s%2Bmz1M0nxj4tLsfU6r3OdThvn%2F89hoPikaEeKOeGdI4xCdACiXCdN7JXTK1I%2BrKfl%2BIcwK5fTQNvdWKc9Onc9rsrnr2ZPl43sP0Zw%3D&X-Amz-Signature=a238e12a77b7162d815d175831803fa9980dbff9a2f32548e0088ba77efaa60e&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Mot de passe incorrect refusé à la connexion, page d'erreur affichée (TC-ET-01).

---

#### Test TC014 Sign off and return to the anonymous home state
- **Test Code:** [code_file](./TC014_Sign_off_and_return_to_the_anonymous_home_state.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/179810080589969//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIKUGYG6RL%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082646Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEIv%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIDLSCl1oySP12It8hGqPtVut1bZpMCtYuFcsCbqkRWgDAiEAwFRKV2fByLHQxwlBigYhtnqMhY9CoBoHfa64OOcAYa4qigQIVBAAGgw2NTQ2NTQ0MjUxMDQiDFY7NLQcX8MvkysVlirnA%2F67524W%2BAx0M2TpIhyi1jjV08IONNl2DzVWE7rsMcAgfred0J9qX7Vj3c%2FG3Xnx3LX%2B5ax8lfqLv6iXcPVbTEcn4%2BmeVfer33FTXwHD4BtcRcJoaaV%2BXAHiJuFGVjbcTxX1zbFwijS0%2FAcZ9vhG0O3Z13UzqzE2Ss6rj7uU2lVleme3ravRah1PjSNIvzth%2BoQK705kqUWVV7t0QZY5WUWzpR5up3X3nht1bwZFBtP6HLxIL9La2YjmiRzjzb39zE4xd1NqlquLyS81gEfdrXN%2FEXRlWUV88sUNgJ9cWuN6cg0pOq0oWEYbBhgKmzLmBMoXtY405ZwGKTD1wCg5zij7MQ3iRDO%2BZXFUEiGCbZcTT0iqP5KAOKpmMSlqc5NS6xYdTr6dcY5GLL5TSp0fRfda9SdnyDnk6P7756FWVee2Q3VHPI7d1rgF4PqInGsihi3frhGe1SqYfmOZWKIytVDVXCbH3m%2B1fgaswESzmUI0OE6yp2zkkst064lsySbAQVFzTlZxoqbwzFieKuFxnOP0a4vHXWVYbMLjBjND8pCkuUQUwL3XXgWPRtiZE1PDWK9WQD5j0b26PG1KN%2FaIQdF98tLZUzkq2Bd2Hu%2FruZm1%2FDmFKznZ%2FLfQLsxFXyDd9PmMlW3fcwUwwImy2QY6lgGsG008%2BHE%2Baw1xi9rvPDTADvsDyKB7cSJu%2FsjoZbjHih2ise%2BPxq1u5MWhw1OvXF9ZpWGuFrqJVLm3wwA7ye0KMO4SdnJGQsUUU3s%2Bmz1M0nxj4tLsfU6r3OdThvn%2F89hoPikaEeKOeGdI4xCdACiXCdN7JXTK1I%2BrKfl%2BIcwK5fTQNvdWKc9Onc9rsrnr2ZPl43sP0Zw%3D&X-Amz-Signature=34e12ab32c7426901f34b53bf65ee6f19100bdb5468f3adf776109060ac9a54a&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Déconnexion (sign off) puis retour à l'état anonyme conformes (cohérent avec TC-FT-06).

---

#### Test TC020 Return to the anonymous home state after signing off
- **Test Code:** [code_file](./TC020_Return_to_the_anonymous_home_state_after_signing_off.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100807760051//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIAXJHPUUR%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082650Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEJD%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIQDL2QS2sLtlH6loUGmfIsJ6GskK046PtIsZuUxwXC3FPgIgDOBnBzW1H0fCJ5wjkKkRbho39SD%2B%2Bph7b8KXw97JGMoqigQIWRAAGgw2NTQ2NTQ0MjUxMDQiDKUbhof0yjkfAdVXpirnA6kycZZg5b1H5RE%2B2HGxv3%2FK2MbdormAZMsAdL2RkmF0mpehV7r7FIalXozy32uU0G3hIr2t%2Bp5sLtBUlCX3CE887l6XUPYFDLM7c5GbR0lDJYE41%2FfnmLNEoeoguzEcieBCZg8jFNOB9KsetCd9unJ7V3AN1ASUv3E0FAB5BHuUgsQ9mdrM1srFaKc2c5Vy4RenTCBfbh8ml17gCA0B8cGkYZEUiHgR2Qwqz8NEJnWGFzvA3scj9GijZ0Wd10wc7zXEX%2BgGqtggVC%2FJBCbxlFG8gtIdKfklo5hmHFxA0Ox15GcHTm%2Fg%2FO60nRLQm1LaKhQ3E5azPcBtABeFFXcnY2%2B3Ai6zOwqbR%2FJ0ayAiHPxwzaAc2Y8C1aPXytPn%2FbHshjyKexqeafgOkf%2B8VZU2fia5lQEc7GwfwibTlqOEm9hZN8a%2F%2BN8%2F2f84LPOvyTDbfZ81NVXh9U8okSoVM4lVVg%2F5uG1oJJ4oH2XNClCGBQDExFnG907edoESv7fZ%2B81cRc3jfka8JskeNbMUS2xODz%2FYh%2Fj6Q%2FGjKRchymVYkEe5EuejRQxg%2Bw95UqvNzsDSUIxpEbnYOziaKAUqAwgA0rtnjhWcYp9Ok0CRoo%2FtOi%2FPQ4vyHmk4B9vpRCmQSK4uSgci6Si25zIwrqGz2QY6lgEHcZ%2Ftq47DdBIVmhra7qTMfJWL8CYPb2OiwzzxneQ1YGYjVcpg8h4AH3vfMzi%2BbDiluKytERuIXKJPEjHoT62lH%2F6vHm7C%2B7nuQa4WO48lP1wHkFX%2F9caAUFQw5FhNO0HxgQ8dPJtVW2zP4I4DHPWzg3oljv2Ist8nP3BBgP%2BAqvBm73n8KtyvVbwtvDHKoM2DG1djGso%3D&X-Amz-Signature=de83bfc2a772779ba3fd0c296ff9c2187456f8f636dc9b4a7633950fcf993b3c&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Retour à l'état anonyme après déconnexion confirmé (doublon fonctionnel de TC014).

---

### Requirement: Recherche de vols
- **Description:** Recherche avec villes, dates, passagers, préférences et classe.

#### Test TC008 Search for roundtrip flights with preferences
- **Test Code:** [code_file](./TC008_Search_for_roundtrip_flights_with_preferences.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100863075019//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIAXJHPUUR%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082745Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEJD%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIQDL2QS2sLtlH6loUGmfIsJ6GskK046PtIsZuUxwXC3FPgIgDOBnBzW1H0fCJ5wjkKkRbho39SD%2B%2Bph7b8KXw97JGMoqigQIWRAAGgw2NTQ2NTQ0MjUxMDQiDKUbhof0yjkfAdVXpirnA6kycZZg5b1H5RE%2B2HGxv3%2FK2MbdormAZMsAdL2RkmF0mpehV7r7FIalXozy32uU0G3hIr2t%2Bp5sLtBUlCX3CE887l6XUPYFDLM7c5GbR0lDJYE41%2FfnmLNEoeoguzEcieBCZg8jFNOB9KsetCd9unJ7V3AN1ASUv3E0FAB5BHuUgsQ9mdrM1srFaKc2c5Vy4RenTCBfbh8ml17gCA0B8cGkYZEUiHgR2Qwqz8NEJnWGFzvA3scj9GijZ0Wd10wc7zXEX%2BgGqtggVC%2FJBCbxlFG8gtIdKfklo5hmHFxA0Ox15GcHTm%2Fg%2FO60nRLQm1LaKhQ3E5azPcBtABeFFXcnY2%2B3Ai6zOwqbR%2FJ0ayAiHPxwzaAc2Y8C1aPXytPn%2FbHshjyKexqeafgOkf%2B8VZU2fia5lQEc7GwfwibTlqOEm9hZN8a%2F%2BN8%2F2f84LPOvyTDbfZ81NVXh9U8okSoVM4lVVg%2F5uG1oJJ4oH2XNClCGBQDExFnG907edoESv7fZ%2B81cRc3jfka8JskeNbMUS2xODz%2FYh%2Fj6Q%2FGjKRchymVYkEe5EuejRQxg%2Bw95UqvNzsDSUIxpEbnYOziaKAUqAwgA0rtnjhWcYp9Ok0CRoo%2FtOi%2FPQ4vyHmk4B9vpRCmQSK4uSgci6Si25zIwrqGz2QY6lgEHcZ%2Ftq47DdBIVmhra7qTMfJWL8CYPb2OiwzzxneQ1YGYjVcpg8h4AH3vfMzi%2BbDiluKytERuIXKJPEjHoT62lH%2F6vHm7C%2B7nuQa4WO48lP1wHkFX%2F9caAUFQw5FhNO0HxgQ8dPJtVW2zP4I4DHPWzg3oljv2Ist8nP3BBgP%2BAqvBm73n8KtyvVbwtvDHKoM2DG1djGso%3D&X-Amz-Signature=2af17540000881222bcbeb4b3916923545ccc7dc9b48ba38616bc11a0346e668&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Recherche aller-retour avec préférences : vols proposés pour le trajet demandé, conforme à TC-FT-08.

---

#### Test TC025 Search flights with same-city and past-date inputs
- **Test Code:** [code_file](./TC025_Search_flights_with_same_city_and_past_date_inputs.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100846118745//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIAXJHPUUR%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082729Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEJD%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIQDL2QS2sLtlH6loUGmfIsJ6GskK046PtIsZuUxwXC3FPgIgDOBnBzW1H0fCJ5wjkKkRbho39SD%2B%2Bph7b8KXw97JGMoqigQIWRAAGgw2NTQ2NTQ0MjUxMDQiDKUbhof0yjkfAdVXpirnA6kycZZg5b1H5RE%2B2HGxv3%2FK2MbdormAZMsAdL2RkmF0mpehV7r7FIalXozy32uU0G3hIr2t%2Bp5sLtBUlCX3CE887l6XUPYFDLM7c5GbR0lDJYE41%2FfnmLNEoeoguzEcieBCZg8jFNOB9KsetCd9unJ7V3AN1ASUv3E0FAB5BHuUgsQ9mdrM1srFaKc2c5Vy4RenTCBfbh8ml17gCA0B8cGkYZEUiHgR2Qwqz8NEJnWGFzvA3scj9GijZ0Wd10wc7zXEX%2BgGqtggVC%2FJBCbxlFG8gtIdKfklo5hmHFxA0Ox15GcHTm%2Fg%2FO60nRLQm1LaKhQ3E5azPcBtABeFFXcnY2%2B3Ai6zOwqbR%2FJ0ayAiHPxwzaAc2Y8C1aPXytPn%2FbHshjyKexqeafgOkf%2B8VZU2fia5lQEc7GwfwibTlqOEm9hZN8a%2F%2BN8%2F2f84LPOvyTDbfZ81NVXh9U8okSoVM4lVVg%2F5uG1oJJ4oH2XNClCGBQDExFnG907edoESv7fZ%2B81cRc3jfka8JskeNbMUS2xODz%2FYh%2Fj6Q%2FGjKRchymVYkEe5EuejRQxg%2Bw95UqvNzsDSUIxpEbnYOziaKAUqAwgA0rtnjhWcYp9Ok0CRoo%2FtOi%2FPQ4vyHmk4B9vpRCmQSK4uSgci6Si25zIwrqGz2QY6lgEHcZ%2Ftq47DdBIVmhra7qTMfJWL8CYPb2OiwzzxneQ1YGYjVcpg8h4AH3vfMzi%2BbDiluKytERuIXKJPEjHoT62lH%2F6vHm7C%2B7nuQa4WO48lP1wHkFX%2F9caAUFQw5FhNO0HxgQ8dPJtVW2zP4I4DHPWzg3oljv2Ist8nP3BBgP%2BAqvBm73n8KtyvVbwtvDHKoM2DG1djGso%3D&X-Amz-Signature=20b894d1367d09d4728e7a4955fba4698d9536e41fd01905f711e5772c555855&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** HIGH
- **Analysis / Findings:** Le test passe mais ne vérifie pas le refus attendu par le PRD : notre suite démontre que même ville (vols à 0 $) et dates passées sont acceptées par l'application (WT-56, WT-57). Écart de couverture : présence de résultats validée, règle métier non vérifiée.

---

### Requirement: Réservation et facture
- **Description:** Achèvement d'une réservation aller-retour et facture émise.

#### Test TC003 Complete a roundtrip reservation and receive an invoice
- **Test Code:** [code_file](./TC003_Complete_a_roundtrip_reservation_and_receive_an_invoice.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100915575917//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIKUGYG6RL%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082836Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEIv%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIDLSCl1oySP12It8hGqPtVut1bZpMCtYuFcsCbqkRWgDAiEAwFRKV2fByLHQxwlBigYhtnqMhY9CoBoHfa64OOcAYa4qigQIVBAAGgw2NTQ2NTQ0MjUxMDQiDFY7NLQcX8MvkysVlirnA%2F67524W%2BAx0M2TpIhyi1jjV08IONNl2DzVWE7rsMcAgfred0J9qX7Vj3c%2FG3Xnx3LX%2B5ax8lfqLv6iXcPVbTEcn4%2BmeVfer33FTXwHD4BtcRcJoaaV%2BXAHiJuFGVjbcTxX1zbFwijS0%2FAcZ9vhG0O3Z13UzqzE2Ss6rj7uU2lVleme3ravRah1PjSNIvzth%2BoQK705kqUWVV7t0QZY5WUWzpR5up3X3nht1bwZFBtP6HLxIL9La2YjmiRzjzb39zE4xd1NqlquLyS81gEfdrXN%2FEXRlWUV88sUNgJ9cWuN6cg0pOq0oWEYbBhgKmzLmBMoXtY405ZwGKTD1wCg5zij7MQ3iRDO%2BZXFUEiGCbZcTT0iqP5KAOKpmMSlqc5NS6xYdTr6dcY5GLL5TSp0fRfda9SdnyDnk6P7756FWVee2Q3VHPI7d1rgF4PqInGsihi3frhGe1SqYfmOZWKIytVDVXCbH3m%2B1fgaswESzmUI0OE6yp2zkkst064lsySbAQVFzTlZxoqbwzFieKuFxnOP0a4vHXWVYbMLjBjND8pCkuUQUwL3XXgWPRtiZE1PDWK9WQD5j0b26PG1KN%2FaIQdF98tLZUzkq2Bd2Hu%2FruZm1%2FDmFKznZ%2FLfQLsxFXyDd9PmMlW3fcwUwwImy2QY6lgGsG008%2BHE%2Baw1xi9rvPDTADvsDyKB7cSJu%2FsjoZbjHih2ise%2BPxq1u5MWhw1OvXF9ZpWGuFrqJVLm3wwA7ye0KMO4SdnJGQsUUU3s%2Bmz1M0nxj4tLsfU6r3OdThvn%2F89hoPikaEeKOeGdI4xCdACiXCdN7JXTK1I%2BrKfl%2BIcwK5fTQNvdWKc9Onc9rsrnr2ZPl43sP0Zw%3D&X-Amz-Signature=4226d5b01f513d73d0d66c8ddccf8ef90a6a2d09be321e00dfef817266938f00&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Réservation aller-retour complète jusqu'à la facture « Reservation Made », conforme au parcours nominal de notre suite (TC-FT-10).

---

### Requirement: Itinéraire
- **Description:** Consultation des réservations, état vide et suppression depuis l'itinéraire.

#### Test TC007 View booked flights in the itinerary
- **Test Code:** [code_file](./TC007_View_booked_flights_in_the_itinerary.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100935967683//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIKUGYG6RL%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082856Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEIv%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIDLSCl1oySP12It8hGqPtVut1bZpMCtYuFcsCbqkRWgDAiEAwFRKV2fByLHQxwlBigYhtnqMhY9CoBoHfa64OOcAYa4qigQIVBAAGgw2NTQ2NTQ0MjUxMDQiDFY7NLQcX8MvkysVlirnA%2F67524W%2BAx0M2TpIhyi1jjV08IONNl2DzVWE7rsMcAgfred0J9qX7Vj3c%2FG3Xnx3LX%2B5ax8lfqLv6iXcPVbTEcn4%2BmeVfer33FTXwHD4BtcRcJoaaV%2BXAHiJuFGVjbcTxX1zbFwijS0%2FAcZ9vhG0O3Z13UzqzE2Ss6rj7uU2lVleme3ravRah1PjSNIvzth%2BoQK705kqUWVV7t0QZY5WUWzpR5up3X3nht1bwZFBtP6HLxIL9La2YjmiRzjzb39zE4xd1NqlquLyS81gEfdrXN%2FEXRlWUV88sUNgJ9cWuN6cg0pOq0oWEYbBhgKmzLmBMoXtY405ZwGKTD1wCg5zij7MQ3iRDO%2BZXFUEiGCbZcTT0iqP5KAOKpmMSlqc5NS6xYdTr6dcY5GLL5TSp0fRfda9SdnyDnk6P7756FWVee2Q3VHPI7d1rgF4PqInGsihi3frhGe1SqYfmOZWKIytVDVXCbH3m%2B1fgaswESzmUI0OE6yp2zkkst064lsySbAQVFzTlZxoqbwzFieKuFxnOP0a4vHXWVYbMLjBjND8pCkuUQUwL3XXgWPRtiZE1PDWK9WQD5j0b26PG1KN%2FaIQdF98tLZUzkq2Bd2Hu%2FruZm1%2FDmFKznZ%2FLfQLsxFXyDd9PmMlW3fcwUwwImy2QY6lgGsG008%2BHE%2Baw1xi9rvPDTADvsDyKB7cSJu%2FsjoZbjHih2ise%2BPxq1u5MWhw1OvXF9ZpWGuFrqJVLm3wwA7ye0KMO4SdnJGQsUUU3s%2Bmz1M0nxj4tLsfU6r3OdThvn%2F89hoPikaEeKOeGdI4xCdACiXCdN7JXTK1I%2BrKfl%2BIcwK5fTQNvdWKc9Onc9rsrnr2ZPl43sP0Zw%3D&X-Amz-Signature=42ead7d94e523f3244bf9cb10f4036fb8372a76252f0f2e969dddb69489416f4&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** Les vols réservés apparaissent dans l'itinéraire de l'utilisateur connecté.

---

#### Test TC016 See the empty itinerary state when no flights are booked
- **Test Code:** [code_file](./TC016_See_the_empty_itinerary_state_when_no_flights_are_booked.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100813935684//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIKUGYG6RL%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082656Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEIv%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIDLSCl1oySP12It8hGqPtVut1bZpMCtYuFcsCbqkRWgDAiEAwFRKV2fByLHQxwlBigYhtnqMhY9CoBoHfa64OOcAYa4qigQIVBAAGgw2NTQ2NTQ0MjUxMDQiDFY7NLQcX8MvkysVlirnA%2F67524W%2BAx0M2TpIhyi1jjV08IONNl2DzVWE7rsMcAgfred0J9qX7Vj3c%2FG3Xnx3LX%2B5ax8lfqLv6iXcPVbTEcn4%2BmeVfer33FTXwHD4BtcRcJoaaV%2BXAHiJuFGVjbcTxX1zbFwijS0%2FAcZ9vhG0O3Z13UzqzE2Ss6rj7uU2lVleme3ravRah1PjSNIvzth%2BoQK705kqUWVV7t0QZY5WUWzpR5up3X3nht1bwZFBtP6HLxIL9La2YjmiRzjzb39zE4xd1NqlquLyS81gEfdrXN%2FEXRlWUV88sUNgJ9cWuN6cg0pOq0oWEYbBhgKmzLmBMoXtY405ZwGKTD1wCg5zij7MQ3iRDO%2BZXFUEiGCbZcTT0iqP5KAOKpmMSlqc5NS6xYdTr6dcY5GLL5TSp0fRfda9SdnyDnk6P7756FWVee2Q3VHPI7d1rgF4PqInGsihi3frhGe1SqYfmOZWKIytVDVXCbH3m%2B1fgaswESzmUI0OE6yp2zkkst064lsySbAQVFzTlZxoqbwzFieKuFxnOP0a4vHXWVYbMLjBjND8pCkuUQUwL3XXgWPRtiZE1PDWK9WQD5j0b26PG1KN%2FaIQdF98tLZUzkq2Bd2Hu%2FruZm1%2FDmFKznZ%2FLfQLsxFXyDd9PmMlW3fcwUwwImy2QY6lgGsG008%2BHE%2Baw1xi9rvPDTADvsDyKB7cSJu%2FsjoZbjHih2ise%2BPxq1u5MWhw1OvXF9ZpWGuFrqJVLm3wwA7ye0KMO4SdnJGQsUUU3s%2Bmz1M0nxj4tLsfU6r3OdThvn%2F89hoPikaEeKOeGdI4xCdACiXCdN7JXTK1I%2BrKfl%2BIcwK5fTQNvdWKc9Onc9rsrnr2ZPl43sP0Zw%3D&X-Amz-Signature=94fd5157fc8670f7cd719705a7013766609ad399826d6335edfd6b89b398a997&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** État vide de l'itinéraire (« No flights have been reserved ») correctement affiché sans réservation.

---

#### Test TC018 Show the empty itinerary state when no bookings exist
- **Test Code:** [code_file](./TC018_Show_the_empty_itinerary_state_when_no_bookings_exist.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/17981008167351//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIAXJHPUUR%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082700Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEJD%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIQDL2QS2sLtlH6loUGmfIsJ6GskK046PtIsZuUxwXC3FPgIgDOBnBzW1H0fCJ5wjkKkRbho39SD%2B%2Bph7b8KXw97JGMoqigQIWRAAGgw2NTQ2NTQ0MjUxMDQiDKUbhof0yjkfAdVXpirnA6kycZZg5b1H5RE%2B2HGxv3%2FK2MbdormAZMsAdL2RkmF0mpehV7r7FIalXozy32uU0G3hIr2t%2Bp5sLtBUlCX3CE887l6XUPYFDLM7c5GbR0lDJYE41%2FfnmLNEoeoguzEcieBCZg8jFNOB9KsetCd9unJ7V3AN1ASUv3E0FAB5BHuUgsQ9mdrM1srFaKc2c5Vy4RenTCBfbh8ml17gCA0B8cGkYZEUiHgR2Qwqz8NEJnWGFzvA3scj9GijZ0Wd10wc7zXEX%2BgGqtggVC%2FJBCbxlFG8gtIdKfklo5hmHFxA0Ox15GcHTm%2Fg%2FO60nRLQm1LaKhQ3E5azPcBtABeFFXcnY2%2B3Ai6zOwqbR%2FJ0ayAiHPxwzaAc2Y8C1aPXytPn%2FbHshjyKexqeafgOkf%2B8VZU2fia5lQEc7GwfwibTlqOEm9hZN8a%2F%2BN8%2F2f84LPOvyTDbfZ81NVXh9U8okSoVM4lVVg%2F5uG1oJJ4oH2XNClCGBQDExFnG907edoESv7fZ%2B81cRc3jfka8JskeNbMUS2xODz%2FYh%2Fj6Q%2FGjKRchymVYkEe5EuejRQxg%2Bw95UqvNzsDSUIxpEbnYOziaKAUqAwgA0rtnjhWcYp9Ok0CRoo%2FtOi%2FPQ4vyHmk4B9vpRCmQSK4uSgci6Si25zIwrqGz2QY6lgEHcZ%2Ftq47DdBIVmhra7qTMfJWL8CYPb2OiwzzxneQ1YGYjVcpg8h4AH3vfMzi%2BbDiluKytERuIXKJPEjHoT62lH%2F6vHm7C%2B7nuQa4WO48lP1wHkFX%2F9caAUFQw5FhNO0HxgQ8dPJtVW2zP4I4DHPWzg3oljv2Ist8nP3BBgP%2BAqvBm73n8KtyvVbwtvDHKoM2DG1djGso%3D&X-Amz-Signature=7d14b1434571d8d2dfe53b742539baba59c1c7a1fa0591cd3ff6590ad91fb5d6&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** LOW
- **Analysis / Findings:** État vide de l'itinéraire confirmé (doublon fonctionnel de TC016).

---

#### Test TC009 Remove a booked flight from the itinerary
- **Test Code:** [code_file](./TC009_Remove_a_booked_flight_from_the_itinerary.py)
- **Test Error:**
  TEST FAILURE
  
  The selected reservation was not removed from the itinerary. After removal was submitted and the page finished updating, the itinerary still showed the selected Denver–Paris roundtrip reservation, and the page continued to list four scheduled flights.
  
  Observations:
  - The selected reservation showed a total charge of $1,400.
  - Its itinerary details still listed Denver to Paris and Paris to Denver.
  - The itinerary still stated that there were four scheduled flights.
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100975207092//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIAXJHPUUR%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082936Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEJD%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIQDL2QS2sLtlH6loUGmfIsJ6GskK046PtIsZuUxwXC3FPgIgDOBnBzW1H0fCJ5wjkKkRbho39SD%2B%2Bph7b8KXw97JGMoqigQIWRAAGgw2NTQ2NTQ0MjUxMDQiDKUbhof0yjkfAdVXpirnA6kycZZg5b1H5RE%2B2HGxv3%2FK2MbdormAZMsAdL2RkmF0mpehV7r7FIalXozy32uU0G3hIr2t%2Bp5sLtBUlCX3CE887l6XUPYFDLM7c5GbR0lDJYE41%2FfnmLNEoeoguzEcieBCZg8jFNOB9KsetCd9unJ7V3AN1ASUv3E0FAB5BHuUgsQ9mdrM1srFaKc2c5Vy4RenTCBfbh8ml17gCA0B8cGkYZEUiHgR2Qwqz8NEJnWGFzvA3scj9GijZ0Wd10wc7zXEX%2BgGqtggVC%2FJBCbxlFG8gtIdKfklo5hmHFxA0Ox15GcHTm%2Fg%2FO60nRLQm1LaKhQ3E5azPcBtABeFFXcnY2%2B3Ai6zOwqbR%2FJ0ayAiHPxwzaAc2Y8C1aPXytPn%2FbHshjyKexqeafgOkf%2B8VZU2fia5lQEc7GwfwibTlqOEm9hZN8a%2F%2BN8%2F2f84LPOvyTDbfZ81NVXh9U8okSoVM4lVVg%2F5uG1oJJ4oH2XNClCGBQDExFnG907edoESv7fZ%2B81cRc3jfka8JskeNbMUS2xODz%2FYh%2Fj6Q%2FGjKRchymVYkEe5EuejRQxg%2Bw95UqvNzsDSUIxpEbnYOziaKAUqAwgA0rtnjhWcYp9Ok0CRoo%2FtOi%2FPQ4vyHmk4B9vpRCmQSK4uSgci6Si25zIwrqGz2QY6lgEHcZ%2Ftq47DdBIVmhra7qTMfJWL8CYPb2OiwzzxneQ1YGYjVcpg8h4AH3vfMzi%2BbDiluKytERuIXKJPEjHoT62lH%2F6vHm7C%2B7nuQa4WO48lP1wHkFX%2F9caAUFQw5FhNO0HxgQ8dPJtVW2zP4I4DHPWzg3oljv2Ist8nP3BBgP%2BAqvBm73n8KtyvVbwtvDHKoM2DG1djGso%3D&X-Amz-Signature=b469ba96224eb85c1a224ebeadc1bf1f5ea5a3e5c05c1ad8d3784e459b2987da&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ❌ Failed
- **Severity:** HIGH
- **Analysis / Findings:** ÉCHEC : la réservation sélectionnée n'a pas été supprimée (l'itinéraire affiche toujours le Denver–Paris aller-retour, total 1 400 $, « four scheduled flights »). Non reproduit dans notre suite avec un compte neuf (TC-FT-11) : piste privilégiée = état partagé du compte de test entre les cas (réservations accumulées, identifiant flightID). À confirmer — ticket WT-65.

---

#### Test TC011 Remove a reservation from the itinerary
- **Test Code:** [code_file](./TC011_Remove_a_reservation_from_the_itinerary.py)
- **Test Error:**
  TEST FAILURE
  
  The selected reservation could not be removed. The itinerary displayed a database synchronization error instead of confirming the removal, so the reservation’s absence could not be verified.
  
  Observations:
  - The page said it could not delete the itinerary because of a database synchronization error.
  - The page asked for the itinerary to be reloaded and the removal retried.
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100944772741//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIKUGYG6RL%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082906Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEIv%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIDLSCl1oySP12It8hGqPtVut1bZpMCtYuFcsCbqkRWgDAiEAwFRKV2fByLHQxwlBigYhtnqMhY9CoBoHfa64OOcAYa4qigQIVBAAGgw2NTQ2NTQ0MjUxMDQiDFY7NLQcX8MvkysVlirnA%2F67524W%2BAx0M2TpIhyi1jjV08IONNl2DzVWE7rsMcAgfred0J9qX7Vj3c%2FG3Xnx3LX%2B5ax8lfqLv6iXcPVbTEcn4%2BmeVfer33FTXwHD4BtcRcJoaaV%2BXAHiJuFGVjbcTxX1zbFwijS0%2FAcZ9vhG0O3Z13UzqzE2Ss6rj7uU2lVleme3ravRah1PjSNIvzth%2BoQK705kqUWVV7t0QZY5WUWzpR5up3X3nht1bwZFBtP6HLxIL9La2YjmiRzjzb39zE4xd1NqlquLyS81gEfdrXN%2FEXRlWUV88sUNgJ9cWuN6cg0pOq0oWEYbBhgKmzLmBMoXtY405ZwGKTD1wCg5zij7MQ3iRDO%2BZXFUEiGCbZcTT0iqP5KAOKpmMSlqc5NS6xYdTr6dcY5GLL5TSp0fRfda9SdnyDnk6P7756FWVee2Q3VHPI7d1rgF4PqInGsihi3frhGe1SqYfmOZWKIytVDVXCbH3m%2B1fgaswESzmUI0OE6yp2zkkst064lsySbAQVFzTlZxoqbwzFieKuFxnOP0a4vHXWVYbMLjBjND8pCkuUQUwL3XXgWPRtiZE1PDWK9WQD5j0b26PG1KN%2FaIQdF98tLZUzkq2Bd2Hu%2FruZm1%2FDmFKznZ%2FLfQLsxFXyDd9PmMlW3fcwUwwImy2QY6lgGsG008%2BHE%2Baw1xi9rvPDTADvsDyKB7cSJu%2FsjoZbjHih2ise%2BPxq1u5MWhw1OvXF9ZpWGuFrqJVLm3wwA7ye0KMO4SdnJGQsUUU3s%2Bmz1M0nxj4tLsfU6r3OdThvn%2F89hoPikaEeKOeGdI4xCdACiXCdN7JXTK1I%2BrKfl%2BIcwK5fTQNvdWKc9Onc9rsrnr2ZPl43sP0Zw%3D&X-Amz-Signature=d88d37b36eadf488108253e6f46b97b0bebef1263c0138bde41d97e7480689aa&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ❌ Failed
- **Severity:** HIGH
- **Analysis / Findings:** ÉCHEC : suppression refusée avec erreur de synchronisation de l'itinéraire (« database synchronization error »), absence de la réservation non vérifiable. Même hypothèse que TC009 (compte partagé multi-réservations) ; à confirmer sur compte neuf — WT-65.

---

### Requirement: Administration du serveur
- **Description:** Ouverture de admin.pl et enregistrement des options de simulation.

#### Test TC001 Open the administration page and save server settings
- **Test Code:** [code_file](./TC001_Open_the_administration_page_and_save_server_settings.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100817381827//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIAXJHPUUR%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082700Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEJD%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIQDL2QS2sLtlH6loUGmfIsJ6GskK046PtIsZuUxwXC3FPgIgDOBnBzW1H0fCJ5wjkKkRbho39SD%2B%2Bph7b8KXw97JGMoqigQIWRAAGgw2NTQ2NTQ0MjUxMDQiDKUbhof0yjkfAdVXpirnA6kycZZg5b1H5RE%2B2HGxv3%2FK2MbdormAZMsAdL2RkmF0mpehV7r7FIalXozy32uU0G3hIr2t%2Bp5sLtBUlCX3CE887l6XUPYFDLM7c5GbR0lDJYE41%2FfnmLNEoeoguzEcieBCZg8jFNOB9KsetCd9unJ7V3AN1ASUv3E0FAB5BHuUgsQ9mdrM1srFaKc2c5Vy4RenTCBfbh8ml17gCA0B8cGkYZEUiHgR2Qwqz8NEJnWGFzvA3scj9GijZ0Wd10wc7zXEX%2BgGqtggVC%2FJBCbxlFG8gtIdKfklo5hmHFxA0Ox15GcHTm%2Fg%2FO60nRLQm1LaKhQ3E5azPcBtABeFFXcnY2%2B3Ai6zOwqbR%2FJ0ayAiHPxwzaAc2Y8C1aPXytPn%2FbHshjyKexqeafgOkf%2B8VZU2fia5lQEc7GwfwibTlqOEm9hZN8a%2F%2BN8%2F2f84LPOvyTDbfZ81NVXh9U8okSoVM4lVVg%2F5uG1oJJ4oH2XNClCGBQDExFnG907edoESv7fZ%2B81cRc3jfka8JskeNbMUS2xODz%2FYh%2Fj6Q%2FGjKRchymVYkEe5EuejRQxg%2Bw95UqvNzsDSUIxpEbnYOziaKAUqAwgA0rtnjhWcYp9Ok0CRoo%2FtOi%2FPQ4vyHmk4B9vpRCmQSK4uSgci6Si25zIwrqGz2QY6lgEHcZ%2Ftq47DdBIVmhra7qTMfJWL8CYPb2OiwzzxneQ1YGYjVcpg8h4AH3vfMzi%2BbDiluKytERuIXKJPEjHoT62lH%2F6vHm7C%2B7nuQa4WO48lP1wHkFX%2F9caAUFQw5FhNO0HxgQ8dPJtVW2zP4I4DHPWzg3oljv2Ist8nP3BBgP%2BAqvBm73n8KtyvVbwtvDHKoM2DG1djGso%3D&X-Amz-Signature=41c43fdb1907602346ae543aa1315e193860e4c202f6106d3d2ed5437d35be16&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** HIGH
- **Analysis / Findings:** Ouverture de la page d'administration et enregistrement des options confirmés (message « Server Reconfigured »). Écart de couverture : le test ne vérifie pas le refus d'accès anonyme exigé par le PRD — notre suite principale démontre que admin.pl est servi sans authentification (WT-53).

---

#### Test TC006 Open the admin page and save server configuration
- **Test Code:** [code_file](./TC006_Open_the_admin_page_and_save_server_configuration.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100809956657//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIKUGYG6RL%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082650Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEIv%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIDLSCl1oySP12It8hGqPtVut1bZpMCtYuFcsCbqkRWgDAiEAwFRKV2fByLHQxwlBigYhtnqMhY9CoBoHfa64OOcAYa4qigQIVBAAGgw2NTQ2NTQ0MjUxMDQiDFY7NLQcX8MvkysVlirnA%2F67524W%2BAx0M2TpIhyi1jjV08IONNl2DzVWE7rsMcAgfred0J9qX7Vj3c%2FG3Xnx3LX%2B5ax8lfqLv6iXcPVbTEcn4%2BmeVfer33FTXwHD4BtcRcJoaaV%2BXAHiJuFGVjbcTxX1zbFwijS0%2FAcZ9vhG0O3Z13UzqzE2Ss6rj7uU2lVleme3ravRah1PjSNIvzth%2BoQK705kqUWVV7t0QZY5WUWzpR5up3X3nht1bwZFBtP6HLxIL9La2YjmiRzjzb39zE4xd1NqlquLyS81gEfdrXN%2FEXRlWUV88sUNgJ9cWuN6cg0pOq0oWEYbBhgKmzLmBMoXtY405ZwGKTD1wCg5zij7MQ3iRDO%2BZXFUEiGCbZcTT0iqP5KAOKpmMSlqc5NS6xYdTr6dcY5GLL5TSp0fRfda9SdnyDnk6P7756FWVee2Q3VHPI7d1rgF4PqInGsihi3frhGe1SqYfmOZWKIytVDVXCbH3m%2B1fgaswESzmUI0OE6yp2zkkst064lsySbAQVFzTlZxoqbwzFieKuFxnOP0a4vHXWVYbMLjBjND8pCkuUQUwL3XXgWPRtiZE1PDWK9WQD5j0b26PG1KN%2FaIQdF98tLZUzkq2Bd2Hu%2FruZm1%2FDmFKznZ%2FLfQLsxFXyDd9PmMlW3fcwUwwImy2QY6lgGsG008%2BHE%2Baw1xi9rvPDTADvsDyKB7cSJu%2FsjoZbjHih2ise%2BPxq1u5MWhw1OvXF9ZpWGuFrqJVLm3wwA7ye0KMO4SdnJGQsUUU3s%2Bmz1M0nxj4tLsfU6r3OdThvn%2F89hoPikaEeKOeGdI4xCdACiXCdN7JXTK1I%2BrKfl%2BIcwK5fTQNvdWKc9Onc9rsrnr2ZPl43sP0Zw%3D&X-Amz-Signature=ea53fc34680484e62459073c1cc8026e8d092afbdb990517e6b4e64bf69d86fe&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** HIGH
- **Analysis / Findings:** Ouverture de l'administration et sauvegarde confirmées. Même écart que TC001 : l'exigence « accès réservé à l'administrateur » du PRD n'est pas vérifiée (WT-53).

---

#### Test TC010 Save server configuration changes
- **Test Code:** [code_file](./TC010_Save_server_configuration_changes.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100804474313//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIKUGYG6RL%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082646Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEIv%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIDLSCl1oySP12It8hGqPtVut1bZpMCtYuFcsCbqkRWgDAiEAwFRKV2fByLHQxwlBigYhtnqMhY9CoBoHfa64OOcAYa4qigQIVBAAGgw2NTQ2NTQ0MjUxMDQiDFY7NLQcX8MvkysVlirnA%2F67524W%2BAx0M2TpIhyi1jjV08IONNl2DzVWE7rsMcAgfred0J9qX7Vj3c%2FG3Xnx3LX%2B5ax8lfqLv6iXcPVbTEcn4%2BmeVfer33FTXwHD4BtcRcJoaaV%2BXAHiJuFGVjbcTxX1zbFwijS0%2FAcZ9vhG0O3Z13UzqzE2Ss6rj7uU2lVleme3ravRah1PjSNIvzth%2BoQK705kqUWVV7t0QZY5WUWzpR5up3X3nht1bwZFBtP6HLxIL9La2YjmiRzjzb39zE4xd1NqlquLyS81gEfdrXN%2FEXRlWUV88sUNgJ9cWuN6cg0pOq0oWEYbBhgKmzLmBMoXtY405ZwGKTD1wCg5zij7MQ3iRDO%2BZXFUEiGCbZcTT0iqP5KAOKpmMSlqc5NS6xYdTr6dcY5GLL5TSp0fRfda9SdnyDnk6P7756FWVee2Q3VHPI7d1rgF4PqInGsihi3frhGe1SqYfmOZWKIytVDVXCbH3m%2B1fgaswESzmUI0OE6yp2zkkst064lsySbAQVFzTlZxoqbwzFieKuFxnOP0a4vHXWVYbMLjBjND8pCkuUQUwL3XXgWPRtiZE1PDWK9WQD5j0b26PG1KN%2FaIQdF98tLZUzkq2Bd2Hu%2FruZm1%2FDmFKznZ%2FLfQLsxFXyDd9PmMlW3fcwUwwImy2QY6lgGsG008%2BHE%2Baw1xi9rvPDTADvsDyKB7cSJu%2FsjoZbjHih2ise%2BPxq1u5MWhw1OvXF9ZpWGuFrqJVLm3wwA7ye0KMO4SdnJGQsUUU3s%2Bmz1M0nxj4tLsfU6r3OdThvn%2F89hoPikaEeKOeGdI4xCdACiXCdN7JXTK1I%2BrKfl%2BIcwK5fTQNvdWKc9Onc9rsrnr2ZPl43sP0Zw%3D&X-Amz-Signature=ce6eb3953a9809c1cbcba134af0aa067e545a152e1be694d962c77259d7fcd44&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** HIGH
- **Analysis / Findings:** Sauvegarde des options d'administration confirmée. Écart de couverture WT-53 identique à TC001/TC006.

---

#### Test TC015 Update multiple administration options and save them together
- **Test Code:** [code_file](./TC015_Update_multiple_administration_options_and_save_them_together.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100814413775//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIAXJHPUUR%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082656Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEJD%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIQDL2QS2sLtlH6loUGmfIsJ6GskK046PtIsZuUxwXC3FPgIgDOBnBzW1H0fCJ5wjkKkRbho39SD%2B%2Bph7b8KXw97JGMoqigQIWRAAGgw2NTQ2NTQ0MjUxMDQiDKUbhof0yjkfAdVXpirnA6kycZZg5b1H5RE%2B2HGxv3%2FK2MbdormAZMsAdL2RkmF0mpehV7r7FIalXozy32uU0G3hIr2t%2Bp5sLtBUlCX3CE887l6XUPYFDLM7c5GbR0lDJYE41%2FfnmLNEoeoguzEcieBCZg8jFNOB9KsetCd9unJ7V3AN1ASUv3E0FAB5BHuUgsQ9mdrM1srFaKc2c5Vy4RenTCBfbh8ml17gCA0B8cGkYZEUiHgR2Qwqz8NEJnWGFzvA3scj9GijZ0Wd10wc7zXEX%2BgGqtggVC%2FJBCbxlFG8gtIdKfklo5hmHFxA0Ox15GcHTm%2Fg%2FO60nRLQm1LaKhQ3E5azPcBtABeFFXcnY2%2B3Ai6zOwqbR%2FJ0ayAiHPxwzaAc2Y8C1aPXytPn%2FbHshjyKexqeafgOkf%2B8VZU2fia5lQEc7GwfwibTlqOEm9hZN8a%2F%2BN8%2F2f84LPOvyTDbfZ81NVXh9U8okSoVM4lVVg%2F5uG1oJJ4oH2XNClCGBQDExFnG907edoESv7fZ%2B81cRc3jfka8JskeNbMUS2xODz%2FYh%2Fj6Q%2FGjKRchymVYkEe5EuejRQxg%2Bw95UqvNzsDSUIxpEbnYOziaKAUqAwgA0rtnjhWcYp9Ok0CRoo%2FtOi%2FPQ4vyHmk4B9vpRCmQSK4uSgci6Si25zIwrqGz2QY6lgEHcZ%2Ftq47DdBIVmhra7qTMfJWL8CYPb2OiwzzxneQ1YGYjVcpg8h4AH3vfMzi%2BbDiluKytERuIXKJPEjHoT62lH%2F6vHm7C%2B7nuQa4WO48lP1wHkFX%2F9caAUFQw5FhNO0HxgQ8dPJtVW2zP4I4DHPWzg3oljv2Ist8nP3BBgP%2BAqvBm73n8KtyvVbwtvDHKoM2DG1djGso%3D&X-Amz-Signature=621fc4beecacbf6aaca2ece502161a9871a7df54d84c39f78c5b758f9e12bdde&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** HIGH
- **Analysis / Findings:** Mise à jour groupée des options et sauvegarde confirmées. Écart WT-53 identique (pas de vérification du refus anonyme).

---

#### Test TC026 Open the server administration page
- **Test Code:** [code_file](./TC026_Open_the_server_administration_page.py)
- **Test Error:**
- **Test Visualization and Result:** https://testsprite-videos.s3.us-east-1.amazonaws.com/e4783408-6051-7001-32d9-f6eed9bd1c61/1798100794272072//tmp/test_task/result.webm?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=ASIAZQ3DRZAIAXJHPUUR%2F20261224%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261224T082637Z&X-Amz-Expires=604800&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEJD%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIQDL2QS2sLtlH6loUGmfIsJ6GskK046PtIsZuUxwXC3FPgIgDOBnBzW1H0fCJ5wjkKkRbho39SD%2B%2Bph7b8KXw97JGMoqigQIWRAAGgw2NTQ2NTQ0MjUxMDQiDKUbhof0yjkfAdVXpirnA6kycZZg5b1H5RE%2B2HGxv3%2FK2MbdormAZMsAdL2RkmF0mpehV7r7FIalXozy32uU0G3hIr2t%2Bp5sLtBUlCX3CE887l6XUPYFDLM7c5GbR0lDJYE41%2FfnmLNEoeoguzEcieBCZg8jFNOB9KsetCd9unJ7V3AN1ASUv3E0FAB5BHuUgsQ9mdrM1srFaKc2c5Vy4RenTCBfbh8ml17gCA0B8cGkYZEUiHgR2Qwqz8NEJnWGFzvA3scj9GijZ0Wd10wc7zXEX%2BgGqtggVC%2FJBCbxlFG8gtIdKfklo5hmHFxA0Ox15GcHTm%2Fg%2FO60nRLQm1LaKhQ3E5azPcBtABeFFXcnY2%2B3Ai6zOwqbR%2FJ0ayAiHPxwzaAc2Y8C1aPXytPn%2FbHshjyKexqeafgOkf%2B8VZU2fia5lQEc7GwfwibTlqOEm9hZN8a%2F%2BN8%2F2f84LPOvyTDbfZ81NVXh9U8okSoVM4lVVg%2F5uG1oJJ4oH2XNClCGBQDExFnG907edoESv7fZ%2B81cRc3jfka8JskeNbMUS2xODz%2FYh%2Fj6Q%2FGjKRchymVYkEe5EuejRQxg%2Bw95UqvNzsDSUIxpEbnYOziaKAUqAwgA0rtnjhWcYp9Ok0CRoo%2FtOi%2FPQ4vyHmk4B9vpRCmQSK4uSgci6Si25zIwrqGz2QY6lgEHcZ%2Ftq47DdBIVmhra7qTMfJWL8CYPb2OiwzzxneQ1YGYjVcpg8h4AH3vfMzi%2BbDiluKytERuIXKJPEjHoT62lH%2F6vHm7C%2B7nuQa4WO48lP1wHkFX%2F9caAUFQw5FhNO0HxgQ8dPJtVW2zP4I4DHPWzg3oljv2Ist8nP3BBgP%2BAqvBm73n8KtyvVbwtvDHKoM2DG1djGso%3D&X-Amz-Signature=223ea4878d9a28095e76963a57a975bc0d4f484d54f51308b166597f7ebd3273&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject
- **Status:** ✅ Passed
- **Severity:** HIGH
- **Analysis / Findings:** Ouverture de la page d'administration confirmée. Écart WT-53 : aucune vérification du refus d'accès sans authentification.

---

## 3️⃣ Coverage & Matching Metrics

- **24/26 tests passés (92.31%)**

| Requirement | Total Tests | ✅ Passed | ❌ Failed |
|-------------|-------------|-----------|------------|
| Accueil et navigation | 2 | 2 | 0 |
| Inscription | 6 | 6 | 0 |
| Connexion et déconnexion | 5 | 5 | 0 |
| Recherche de vols | 2 | 2 | 0 |
| Réservation et facture | 1 | 1 | 0 |
| Itinéraire | 5 | 3 | 2 |
| Administration du serveur | 5 | 5 | 0 |
| **Total** | **26** | **24** | **2** |

---

## 4️⃣ Key Gaps / Risks

> **24/26 tests passés (92,31 %).** Exécution autonome complète de bout en bout : PRD uploadé → PRD standardisé → plan de 26 cas → code Playwright (Python) généré → exécution navigateur via tunnel vers le serveur local → rapports vidéo/dashboard.
>
> **Risque 1 — Suppression d'itinéraire (TC009, TC011 en échec).** La réservation sélectionnée n'est pas supprimée / erreur de synchronisation. Non reproduit dans la suite principale avec un compte neuf (TC-FT-11 ✅) : hypothèse principale = compte de test partagé entre les cas TestSprite (réservations accumulées, identifiant flightID). À confirmer par rejeu sur compte neuf — ticket WT-65.
> **Risque 2 — Administration (WT-53 non détecté).** Les 5 tests admin passent sur l'ouverture et la sauvegarde, mais aucun ne vérifie le refus d'accès anonyme exigé par le PRD, alors que admin.pl est servi sans authentification (démontré par notre suite PT). Faux sentiment de conformité sur cette exigence.
> **Risque 3 — Règles métier limites (WT-56/WT-57 non détectés).** TC025 (même ville + dates passées) passe sans asserter le refus attendu : vols à 0 $ et dates passées restent acceptés par l'application.
> **Risque 4 — Couverture BT/PT absente.** Aucun cas TestSprite sur : nombre de passagers 0/négatif/extrême (WT-55), carte invalide/vide (WT-58), XSS stockée (WT-59), mot de passe dans l'URL (WT-60), mot de passe en clair (WT-61), achat sans compte (WT-54), isolation entre comptes. Le périmètre généré est orienté parcours fonctionnels et validations d'inscription/connexion — sur ce périmètre, concordance totale avec notre suite (inscription, username pris, mots de passe non concordants, format username, mauvais mot de passe, recherche, achat/facture, itinéraire vide, sign off).
> **Conclusion.** TestSprite complète utilement la suite principale (génération zéro-code, exécution navigateur réelle, rapports vidéo) mais ne la remplace pas : nos tests BT/PT déterministes restent nécessaires pour les limites et la sécurité. Les deux échecs TestSprite sont tracés (WT-65) et le taux de réussite plus élevé (92 %) s'explique par le périmètre fonctionnel du plan généré, pas par une meilleure qualité mesurée de l'application.
