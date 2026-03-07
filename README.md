# Project_template

Это шаблон для решения проектной работы. Структура этого файла повторяет структуру заданий. Заполняйте его по мере работы над решением.

# Задание 1. Анализ и планирование

<aside>

Чтобы составить документ с описанием текущей архитектуры приложения, можно часть информации взять из описания компании и условия задания. Это нормально.

</aside

### 1. Описание функциональности монолитного приложения

**Управление отоплением:**

- Пользователи могут удалённо включать/выключать отопление в своих домах.
- Система поддерживает добавление/обновление/удаления датчика.

**Мониторинг температуры:**

- Пользователи могут получать данные о температуре с датчиков, установленных в домах.
- Система поддерживает просмотр текущей температуры в своих домах через веб-интерфейс.


### 2. Анализ архитектуры монолитного приложения

Перечислите здесь основные особенности текущего приложения: какой язык программирования используется, какая база данных, как организовано взаимодействие между компонентами и так далее.

- Язык программирования: **Go**

- База данных: **PostgreSQL**
- Архитектура: **Монолитная**, все компоненты системы (обработка запросов, бизнес-логика, работа с данными) находятся в рамках одного приложения.
- Взаимодействие: **Синхронное**, запросы обрабатываются последовательно.
- Масштабируемость: **Ограничена, так как монолит** сложно масштабировать по частям.
- Развертывание: Требует остановки всего приложения.

### 3. Определение доменов и границы контекстов
* Домен "Управление отоплением"
    * Поддомен "Управление отоплением"
        * Контекст "Управление отопительным оборудованием"
        * Контекст "Управление состоянием отопления"
    * Поддомен "Мониторинг температуры"
        * Контекст "Сбор температурной телеметрии"
        * Контекст "Мониторинг температуры"

* Домен "Управление устройствами"
    * Поддомен "Интеграция устройств"
        * Контекст "Управление датчиками температуры"
        * Контекст "Управление контроллером отопления"
    * Поддомен "Подключение оборудования"
        * Контекст "Регистрация оборудования"
        * Контекст "Установка системы"

* Домен "Управление объектом"
    * Поддомен "Дом"
        * Контекст "Управление домом"
        * Контекст "Управление комнатами"

* Домен "Пользователи и доступ"
    * Поддомен "Пользователи"
        * Контекст "Управление пользователями"
        * Контекст "Контроль доступа"

### **4. Проблемы монолитного решения**
1. Проблемы с маштабируемостью. С монолитной архитектурой не получится масштабировать только одну часть — придётся масштабировать приложение целиком.
2. Не будет возможности раздельного деплоя сервисов.
3. Изменения в одной части приложения могут непредсказуемо влиять на другие части. 
4. При каждом изменении приходится тестировать всё приложение целиком.



### 5. Визуализация контекста системы — диаграмма С4

![Context_WarmHouse-WarmHouse_System_Context_Diagram.png](diagrams%2Fcontext%2FContext_WarmHouse-WarmHouse_System_Context_Diagram.png)

В этом задании вам нужно предоставить только диаграммы в модели C4. Мы не просим вас отдельно описывать получившиеся микросервисы и то, как вы определили взаимодействия между компонентами To-Be системы. Если вы правильно подготовите диаграммы C4, они и так это покажут.

**Диаграмма контейнеров (Containers)**

![Container-SmartHouse_Container_Diagram.png](diagrams%2Fcontainer%2FContainer-SmartHouse_Container_Diagram.png)

**Диаграмма компонентов (Components)**

![Component_AuthService-Auth_Service___Component_Diagram.png](diagrams%2Fcomponent%2FComponent_AuthService-Auth_Service___Component_Diagram.png)
![Component_DeviceControlService-Device_Control_Service___Component_Diagram.png](diagrams%2Fcomponent%2FComponent_DeviceControlService-Device_Control_Service___Component_Diagram.png)
![Component_HouseControlService-House_Control_Service___Component_Diagram.png](diagrams%2Fcomponent%2FComponent_HouseControlService-House_Control_Service___Component_Diagram.png)
![Component_TelemetryControlService-Telemetry_Control_Service___Component_Diagram.png](diagrams%2Fcomponent%2FComponent_TelemetryControlService-Telemetry_Control_Service___Component_Diagram.png)
**Диаграмма кода (Code)**

![ER-Smart_House_System_ER_Diagram.png](diagrams%2FER%2FER-Smart_House_System_ER_Diagram.png)

# Задание 3. Разработка ER-диаграммы

![title_Smart_House_System_ER_Diagram.png](diagrams%2FER%2Ftitle_Smart_House_System_ER_Diagram.png)

# Задание 4. Создание и документирование API

### 1. Тип API

Для моей системы оптимально разделение: REST API для управления сущностями (CRUD) и AsyncAPI для работы с потоками данных и событиями в шине RabbitMQ.

### 2. Документация API


#### Асинхронное взаимодействие

**AsyncAPI**

Спецификация событийной части системы (RabbitMQ / AMQP):

- [AsyncApi_SmartHouse.yaml](diagrams/api/AsyncApi_SmartHouse.yaml)

---

#### Синхронное взаимодействие (REST API)

**Device Control Service**

OpenAPI спецификация сервиса управления устройствами:

- [OpenApi_DeviceControlService.yaml](diagrams/api/DeviceControlService/OpenApi_DeviceControlService.yaml)

**Telemetry Control Service**

OpenAPI спецификация сервиса обработки телеметрии:

- [OpenApi_TelemetryControlService.yaml](diagrams/api/TelemetryControlService/OpenApi_TelemetryControlService.yaml)

# Задание 5. Работа с docker и docker-compose

Перейдите в apps.

Там находится приложение-монолит для работы с датчиками температуры. В README.md описано как запустить решение.

Вам нужно:

1) сделать простое приложение temperature-api на любом удобном для вас языке программирования, которое при запросе /temperature?location= будет отдавать рандомное значение температуры.

Locations - название комнаты, sensorId - идентификатор названия комнаты

```
	// If no location is provided, use a default based on sensor ID
	if location == "" {
		switch sensorID {
		case "1":
			location = "Living Room"
		case "2":
			location = "Bedroom"
		case "3":
			location = "Kitchen"
		default:
			location = "Unknown"
		}
	}

	// If no sensor ID is provided, generate one based on location
	if sensorID == "" {
		switch location {
		case "Living Room":
			sensorID = "1"
		case "Bedroom":
			sensorID = "2"
		case "Kitchen":
			sensorID = "3"
		default:
			sensorID = "0"
		}
	}
```

2) Приложение следует упаковать в Docker и добавить в docker-compose. Порт по умолчанию должен быть 8081

3) Кроме того для smart_home приложения требуется база данных - добавьте в docker-compose файл настройки для запуска postgres с указанием скрипта инициализации ./smart_home/init.sql

Для проверки можно использовать Postman коллекцию smarthome-api.postman_collection.json и вызвать:

- Create Sensor
- Get All Sensors

Должно при каждом вызове отображаться разное значение температуры

Ревьюер будет проверять точно так же.


