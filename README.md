![PlantMind AI](./plantmind-banner.png)

*Concept illustration of the PlantMind AI system.*

# PlantMind AI

### AI-Powered, Resource-Aware Greenhouse Control System

PlantMind AI is an intelligent greenhouse management platform that combines autonomous environmental control, IoT, artificial intelligence, computer vision, and resource optimization.

Developed as a B.Sc. Software Engineering final-year project at Shenkar College (2026), the system integrates hardware, backend services, cloud infrastructure, and a responsive web dashboard.

## Project Overview

PlantMind AI addresses the challenges of maintaining optimal plant-growing conditions while managing water, electricity, and fertilizer consumption.

The system continuously monitors environmental conditions, controls physical equipment, analyzes plant health and growth, and generates AI-powered recommendations within configurable operating budgets.

A human-in-the-loop approval mechanism ensures that AI-generated recommendations cannot directly modify active control targets.

## Key Features

### Autonomous Environmental Control

- Real-time environmental sensor monitoring.
- PID-based temperature and lighting regulation.
- Hysteresis-based irrigation and fertilization.
- Automatic and manual operation modes.
- PWM-based actuator control.
- Sensor failure handling and safety mechanisms.

### AI-Powered Decision Making

- LLM-based environmental optimization.
- Analysis of historical sensor measurements.
- Plant health and growth assessment.
- Structured setpoint recommendations.
- Confidence scores and recommendation explanations.
- Safety validation of AI-generated outputs.

### Resource and Budget Management

- Water, electricity, and fertilizer consumption tracking.
- Configurable operating budgets.
- Resource cost calculation.
- Budget-aware recommendation evaluation.
- Safety-constrained recommendation adjustments.
- Human approval before applying changes.

### Computer Vision

- Multi-camera image acquisition.
- Plant growth measurements.
- Historical growth tracking.
- Plant health and disease assessment through Plant.id.
- Cloud-based image storage.

### Web Dashboard

- Responsive React-based user interface.
- Real-time environmental monitoring.
- Interactive actuator controls.
- Resource consumption and cost visualization.
- Plant health and growth analytics.
- AI recommendations and budget decisions.
- Recommendation approval and rejection.
- Live camera views.

## System Architecture

PlantMind AI implements a hierarchical three-layer feedback architecture.

```mermaid
flowchart TD
    S[Environmental Sensors] --> L1

    subgraph Control["Layer 1 - Real-Time Control"]
        L1[Sensor Processing]
        L1 --> C[PID and Hysteresis Controllers]
        C --> ESP[ESP32 Controller]
        ESP --> A[Actuators]
    end

    A --> E[Greenhouse Environment]
    E --> S

    L1 --> DB[(MongoDB Atlas)]

    CAM[USB Cameras] --> CV[Plant Health and Growth Analysis]
    CAM --> S3[AWS S3]

    CV --> L2
    DB --> L2

    subgraph Intelligence["Layer 2 - AI Advisory"]
        L2[AI Advisor]
        L2 --> V[Safety Validation]
    end

    V --> L3

    R[Resource Consumption] --> L3
    B[Budget Configuration] --> L3

    subgraph Management["Layer 3 - Budget Management"]
        L3[Budget Manager]
        L3 --> D[Budget Decision]
    end

    D --> H{Human Approval}

    H -->|Approved| SP[Update Active Setpoints]
    H -->|Rejected| K[Keep Current Setpoints]

    SP --> C

    UI[React Dashboard] <-->|REST API| API[Flask Backend]
    API --> L1
    API --> DB
    D --> API
    UI --> H
```

### Layer 1 - Real-Time Control

Maintains the currently approved environmental setpoints using continuous sensor measurements and classical control algorithms.

This layer operates independently of AI and external cloud services, allowing essential greenhouse control to continue during service outages.

### Layer 2 - AI Advisory

Analyzes:

- Current environmental measurements.
- Historical sensor statistics.
- Active environmental setpoints.
- Plant health assessment.
- Plant growth measurements.
- Resource consumption.

The AI Advisor generates structured recommendations containing suggested changes, reasoning, and confidence scores.

Recommendations are validated against predefined safety constraints before being forwarded for budget evaluation.

### Layer 3 - Budget Management

Evaluates AI recommendations against operating costs, resource availability, and safety constraints.

Supported decisions:

| Decision | Description |
| --- | --- |
| APPROVE | Accept the proposed recommendation for human review |
| MODIFY | Adjust the recommendation to respect budget constraints |
| BLOCK | Prevent invalid or outdated recommendations |
| ALERT_ONLY | Notify the user when safe cost reductions are unavailable |

Approved recommendations are applied only after explicit human confirmation.

## Technical Stack

| Category | Technologies |
| --- | --- |
| Programming | Python, JavaScript, C/C++ |
| Frontend | React, HTML, CSS |
| Backend | Flask, REST API |
| Database | MongoDB Atlas |
| Cloud Storage | AWS S3 |
| Artificial Intelligence | OpenAI API, LLM-based recommendations |
| Computer Vision | Image-based plant growth analysis |
| Plant Health | Plant.id API |
| Messaging | MQTT, HiveMQ |
| Hardware | Raspberry Pi 5, ESP32 |
| Communication | I2C, UART, RS485, GPIO |
| Control Algorithms | PID, Hysteresis, PWM |
| Notifications | Gmail SMTP |
| Version Control | Git, GitHub |

## Hardware Components

- Raspberry Pi 5 as the main controller and backend server.
- ESP32 as the dedicated actuator controller.
- Air temperature and humidity sensors.
- Soil moisture, temperature, pH, and EC sensors.
- Light intensity sensors.
- Water flow sensors.
- Electricity consumption monitoring.
- Three USB cameras.
- LED grow lights.
- Heating and ventilation systems.
- Water and fertilizer pumps.

## Backend and API

The Flask backend coordinates sensor acquisition, actuator control, historical data storage, AI recommendations, budget evaluation, and communication with external services.

Representative API endpoints:

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/api/sensors` | Retrieve sensor measurements |
| GET | `/api/actuators` | Retrieve actuator states |
| POST | `/api/actuators/{device}` | Control a specific actuator |
| GET | `/api/operation_mode` | Retrieve current operation mode |
| POST | `/api/operation_mode` | Update operation mode |
| GET | `/api/setpoints` | Retrieve active setpoints |
| POST | `/api/setpoints` | Update setpoints |

Additional interfaces support plant health analysis, image capture, growth measurements, AI recommendations, and budget management.

## Safety and Reliability

- Validation of sensor measurements.
- Safe handling of missing or invalid readings.
- Pump shutdown during system initialization.
- Safety limits on AI-generated recommendations.
- Rejection of outdated recommendations.
- Hardware initialization retry mechanisms.
- Exception handling for external services.
- Separation of real-time control from cloud-dependent components.
- Human-in-the-loop approval for higher-level decisions.

## System Validation

The system was evaluated using:

- Automated software and regression testing.
- Hardware-in-the-loop testing.
- Controlled fault injection.
- Functional testing of the three control layers.
- Safety and recommendation validation.
- Historical greenhouse data analysis.

Validated scenarios included:

- Automatic ventilation in response to excessive temperature.
- AI-generated recommendations based on soil conditions.
- Rejection of stale AI recommendations.
- Repeated image acquisition and plant growth measurement.

During the final monitored plant cycle, nine growth measurements were recorded between June 20 and June 29, 2026.

The results validated the growth-monitoring pipeline while identifying measurement consistency as an area for further improvement.

## Repository Structure

```text
PlantMindAi/
├── Backend/
├── Frontend/
├── plant-growth-calculator/
├── EXPLAIN_THE_PROJECT.md
├── HOW_TO_RUN.md
├── AGENT.md
├── .gitignore
└── README.md
```

## Getting Started

Clone the repository:

```bash
git clone https://github.com/AhmdBdarnh/PlantMindAi.git
cd PlantMindAi
```

For hardware configuration, dependency installation, and execution instructions, refer to:

- [Setup and Execution Guide](HOW_TO_RUN.md)
- [Detailed Project Explanation](EXPLAIN_THE_PROJECT.md)

Full system operation requires the corresponding greenhouse hardware and configured external services.

Never commit API keys, database credentials, or other sensitive configuration values to the repository.

## Project Limitations

- The system was developed and evaluated using lettuce as the representative plant type.
- Some AI and cloud-based features require internet connectivity.
- Computer vision measurements can be affected by lighting and segmentation conditions.
- Some cultivation activities remain manual.

## Personal Contribution — Ahmad Badarne

### Layer 1 — Real-Time Environmental Control

- Developed and maintained Python-based autonomous environmental control logic.
- Implemented PID-based temperature and lighting regulation.
- Developed hysteresis-based irrigation and fertilization control with graduated activation pulses and absorption intervals.
- Integrated environmental sensor readings with actuator control through Raspberry Pi and ESP32.
- Implemented safety mechanisms to prevent unsafe actuator operations and handle invalid sensor readings.

### Layer 2 — AI Advisory and External API Integration

- Integrated the Plant.id API for image-based plant health and disease assessment.
- Developed backend workflows for transmitting captured plant images to external analysis services and processing their responses.
- Integrated the OpenAI API to generate intelligent environmental setpoint recommendations.
- Prepared structured AI inputs combining real-time sensor readings, 24-hour environmental statistics, active setpoints, plant health results, growth measurements, and resource consumption.
- Integrated AI-generated recommendations into the greenhouse's layered decision-making architecture.
- Supported a human-in-the-loop workflow to ensure AI recommendations are reviewed before being applied to physical hardware.


## Project Team

Final-year development team:

- Ahmad Badarne
- Ibraheem Abo Raya
- Hade Bayaa

### Academic Supervisors

- Dr. Amit Resh
- Dr. Yigal Hoffner

### Academic Institution

Shenkar College of Engineering, Design and Art

Department of Software Engineering

B.Sc. Final-Year Project | 2026

---

PlantMind AI demonstrates the integration of full-stack software engineering, embedded systems, cloud services, and responsible artificial intelligence to solve a real-world agricultural problem.
