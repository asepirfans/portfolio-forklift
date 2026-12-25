// Content of asepirfans.web.id as it was on 24 December 2026.
export const PROJECTS = [
 {
  "slug": "automated-escape-detection-ocr",
  "title": "Automated Escape Detection: Industrial OCR Inspection System",
  "role": "Automation & Software Engineer",
  "year": "2025",
  "result": "Defect escapes reduced from multiple weekly incidents to 0–1",
  "overview": [
   "Operators previously verified the LCD display of remote-control units manually to confirm that the text \"INITIAL SETTING\" appeared correctly during inspection. Because the task was repetitive and depended on visual judgement, it introduced the risk of missed defects and inconsistent inspection results.",
   "I developed an OCR-based vision inspection system that automatically detects and validates the \"INITIAL SETTING\" text on the LCD using a single industrial camera. The captured image is divided into four inspection regions, allowing multiple remote units to be checked within one inspection cycle."
  ],
  "outcome": [
   "Automated the manual verification of the \"INITIAL SETTING\" LCD message.",
   "Enabled up to 4 remote units to be inspected from a single camera frame.",
   "Improved inspection consistency by replacing subjective visual checks with OCR-based validation.",
   "Reduced repetitive operator workload during LCD inspection.",
   "Improved traceability by recording PASS / FAIL inspection results in the database."
  ],
  "details": [
   "Single-Camera Multi-Unit Inspection: One industrial camera captures all remote units positioned in the jig and splits the frame into 4 independent ROI zones.",
   "LCD-Specific OCR Pipeline: The vision pipeline focuses on the LCD area and extracts the displayed text for validation.",
   "Target String Validation: OCR output is normalized and compared against the expected value: \"INITIAL SETTING\".",
   "Image Preprocessing: Perspective correction, contrast enhancement, and binarization are applied to improve LCD text readability.",
   "Independent ROI Evaluation: Each remote unit is evaluated separately, allowing individual PASS / FAIL results within the same camera frame.",
   "Real-Time Operator Feedback: Inspection status is displayed immediately for each inspection region.",
   "Database Logging: Inspection results are stored for traceability and later analysis."
  ],
  "flow": "[Part in Jig]\n      │\n      ▼\n[Single Industrial Camera]\n      │\n      ▼\n[Python Vision System]\n  ├─ Perspective Correction\n  ├─ 4-ROI Splitting\n  ├─ Image Preprocessing\n  ├─ OCR Extraction\n  └─ Database Validation\n      │\n      ▼\n[Inspection Decision]\n    ┌───────┐\n    ▼       ▼\n [PASS]   [FAIL]\n    │       │\n    └───┬───┘\n        ▼\n[Inspection Result DB]",
  "tech": [
   "Python",
   "Computer Vision (OpenCV, YOLO)",
   "OCR (Optical Character Recognition)",
   "Tkinter (Desktop GUI)",
   "PostgreSQL"
  ],
  "lesson": "Industrial automation demands defensive programming against noisy electrical signals and mechanical variances. Physical jig tolerance and lighting geometry matter as much as the algorithm itself.",
  "photos": [
   [
    "automated-escape-detection-ocr-0.webp",
    "Automated Escape Detection, picture 1"
   ],
   [
    "automated-escape-detection-ocr-1.webp",
    "Automated Escape Detection, picture 2"
   ]
  ],
  "video": false,
  "youtube": "Jb7dx713TNc",
  "links": []
 },
 {
  "slug": "aiml-quality-inspection-ng-detection",
  "title": "AI/ML Quality Inspection: Computer Vision NG Defect Detection",
  "role": "Automation & Software Engineer",
  "year": "2026",
  "result": "Achieved 96.4% mAP@0.5 on production test dataset",
  "overview": [
   "An automated visual inspection system powered by fine-tuned deep learning object detection models. The system inspects manufactured parts in real time, detecting missing domsheet pcb that previously bypassed manual operator checks."
  ],
  "outcome": [
   "Automated visual defect inspection and reduced dependency on continuous manual operator checking.",
   "Prevented detected NG parts from proceeding to the pick-and-place process through PLC interlock integration.",
   "Improved defect traceability by recording inspection results, confidence scores, and system events.",
   "Reduced response time to production defects by automatically triggering warning lamps and alarms when NG conditions are detected.",
   "Improved inspection consistency by applying the same AI-based validation criteria to every inspected part.",
   "Enabled real-time monitoring of OK / NG counts, processing latency, and inspection status from a centralized dashboard."
  ],
  "details": [
   "AI-Based Defect Detection: Detects and localizes visual abnormalities on PCB assemblies using bounding boxes and confidence scores.",
   "PLC Production Interlock: Inspection results are integrated with the PLC to control whether the production sequence is allowed to continue.",
   "Fail-Safe NG Handling: An NG result automatically blocks the pick-and-place process until the condition is acknowledged or reset.",
   "Visual & Audible Alarm: Defect detection activates a warning lamp and alarm to immediately notify the operator.",
   "Automatic Production Permission: An OK result sends a production-ready signal to the PLC, allowing the pick-and-place sequence to continue.",
   "Real-Time Vision Processing: The Python-based AI pipeline processes inspection images locally for low-latency decision making.",
   "Realtime Inspection Dashboard: Displays detection images, bounding boxes, OK / NG status, processing time, counters, and system logs.",
   "Traceability: Inspection results and defect information can be stored for production analysis and quality tracking."
  ],
  "flow": "                         DEFECT AI INSPECTOR\n┌─────────────────────────────────────────────────────┐\n│                INSPECTION HARDWARE                  │\n│                                                     │\n│  [Part / PCB Jig] → [Sensor] → [Industrial Camera] │\n└──────────────────────────┬──────────────────────────┘\n                           │\n                           │ Image Frame\n                           ▼\n┌─────────────────────────────────────────────────────┐\n│                  AI VISION ENGINE                   │\n│                                                     │\n│  Image Acquisition                                  │\n│        ↓                                            │\n│  Image Preprocessing                                │\n│        ↓                                            │\n│  ROI Extraction                                     │\n│        ↓                                            │\n│  AI Defect Detection                                │\n│        ↓                                            │\n│  Bounding Box + Confidence                          │\n│        ↓                                            │\n│  OK / NG Decision                                   │\n└──────────────────────────┬──────────────────────────┘\n                           │\n                   ┌───────┴───────┐\n                   ▼               ▼\n                  OK               NG\n                   │               │\n                   │               ├────► [Warning Lamp]\n                   │               │\n                   │               ├────► [Alarm / Buzzer]\n                   │               │\n                   │               └────► [PLC Interlock]\n                   │                         │\n                   │                         ▼\n                   │                  Block Pick & Place\n                   │\n                   └──────────────► [PLC]\n                                     │\n                                     ▼\n                              Allow Pick & Place",
  "tech": [
   "PLC (Mitsubishi, Omron, Siemens, LS)",
   "Modbus Protocol (RTU/TCP)",
   "Industrial Electrical Wiring & Safety",
   "Python",
   "Computer Vision (OpenCV, YOLO)",
   "FastAPI",
   "Tkinter (Desktop GUI)"
  ],
  "lesson": "Real-world dataset curation and domain-specific lighting setup represent 80% of successful computer vision deployment in industrial environments.",
  "photos": [
   [
    "aiml-quality-inspection-ng-detection-0.webp",
    "AI/ML Quality Inspection, picture 1"
   ],
   [
    "aiml-quality-inspection-ng-detection-1.webp",
    "AI/ML Quality Inspection, picture 2"
   ],
   [
    "aiml-quality-inspection-ng-detection-2.webp",
    "AI/ML Quality Inspection, picture 3"
   ]
  ],
  "video": false,
  "youtube": "ptheUZkooz8",
  "links": []
 },
 {
  "slug": "autonomous-mobile-archive-cabinet-robot",
  "title": "Autonomous Mobile Archive Cabinet Robot System",
  "role": "Automation & Backend Engineer",
  "year": "2024",
  "result": "Document retrieval time dropped from 10+ minutes to under 45 seconds",
  "overview": [
   "Developed for PT Samudra Teknologi Pertiwi, this autonomous mobile archive cabinet system automates physical document storage and retrieval. The project combines electromechanical motion mechanisms, industrial PLC controllers, microcomputer bridges, and a centralized web API."
  ],
  "outcome": [
   "Successfully deployed and demonstrated physical document automation, demonstrating reliable hardware-software co-design and industrial communication mastery."
  ],
  "details": [
   "User Request: Operator inputs binder ID into terminal.",
   "Coordinate Mapping: Backend translates binder ID to shelf coordinate (X, Y, Z).",
   "Dispatch: Command sent via Modbus to PLC registers.",
   "Motion Execution: Motor drives cabinet to open appropriate aisle; indicator lights guide operator; physical safety bumpers halt motion instantly on obstacle contact."
  ],
  "flow": "[Web Interface / ERP System]\n             │ (HTTP / REST)\n             ▼\n[Raspberry Pi Gateway (Python / Flask)]\n             │ (Modbus RTU over RS485)\n             ▼\n[Industrial PLC Controller (Omron / Mitsubishi)]\n             │\n     ┌───────┼───────┐\n     ▼       ▼       ▼\n[Motor Drive] [Sensors & Encoders] [Safety Interlocks / Estop]",
  "tech": [
   "PLC (Mitsubishi, Omron, Siemens, LS)",
   "Modbus Protocol (RTU/TCP)",
   "Raspberry Pi",
   "Industrial Electrical Wiring & Safety",
   "Python",
   "Flask",
   "MySQL"
  ],
  "lesson": "In robotics, software reliability is only as good as the electrical grounding and mechanical safety interlocks underneath it.",
  "photos": [
   [
    "autonomous-mobile-archive-cabinet-robot-0.webp",
    "Autonomous Mobile Archive Cabinet Robot System, picture 1"
   ]
  ],
  "video": false,
  "youtube": "LqyLD-VWJsE",
  "links": []
 },
 {
  "slug": "industrial-iot-machine-telemetry-pipeline",
  "title": "Industrial IoT & Machine Telemetry Pipeline",
  "role": "Automation & Software Engineer",
  "year": "2025",
  "result": "99.8% data collection uptime across continuous shifts",
  "overview": [
   "An industrial telemetry acquisition system at PT Samjin Indonesia designed to capture operational metrics, cycle counts, power status, and error states directly from factory machines, replacing manual paper logs with automated real-time dashboards."
  ],
  "outcome": [
   "Delivered actionable OEE (Overall Equipment Effectiveness) visibility, empowering management to optimize cycle bottlenecks and schedule preventive maintenance effectively."
  ],
  "details": [
   "Sensor Ingestion: ESP32 continuously polls PLC Modbus holding registers.",
   "Event Detection: When a machine status changes (Running -> Idle -> Error), payload is published to MQTT broker.",
   "Alerting: If idle state exceeds 3 minutes without operator code, notifications are triggered to line leaders."
  ],
  "flow": "[Assembly Machines / PLCs]\n             │ (Modbus RS485)\n             ▼\n[ESP32 Edge Microcontrollers]\n             │ (MQTT / Wi-Fi & Ethernet)\n             ▼\n[Central Telemetry Server]\n  ├─ Real-Time WebSocket Broadcaster\n  ├─ Time-Series Aggregator (PostgreSQL)\n  └─ Anomaly Rule Engine\n             │\n     ┌───────┴───────┐\n     ▼               ▼\n[Supervisor Web Dashboard] [Desktop Floor Display]",
  "tech": [
   "ESP32 & Microcontrollers",
   "Modbus Protocol (RTU/TCP)",
   "Python",
   "PostgreSQL",
   "Next.js",
   "TypeScript",
   "Industrial Electrical Wiring & Safety"
  ],
  "lesson": "Edge microcontrollers in manufacturing must be treated with the same fault-tolerant considerations as enterprise servers, including local buffering and hardware watchdogs.",
  "photos": [],
  "video": false,
  "youtube": "",
  "links": []
 },
 {
  "slug": "factory-digitalization-suite",
  "title": "Factory Digitalization Suite: Inspection, Output & Overtime Systems",
  "role": "Automation & Software Engineer",
  "year": "2024",
  "result": "100% paperless operation across 3 core departments",
  "overview": [
   "A custom internal web and desktop software suite built from scratch at PT Samjin Indonesia to eliminate paper procurement costs, improve data integrity, and provide instantaneous operational analytics across quality, production, and HR workflows."
  ],
  "outcome": [
   "Successfully unified factory data pipelines, eliminated physical record loss, and earned top recognition in the company's annual innovation awards."
  ],
  "details": [
   "Material Scan: Operator scans supplier QR code; system auto-fills part specs and acceptable tolerance limits.",
   "Instant Calculation: Input measurements are instantly evaluated against upper/lower control limits.",
   "Auto Reporting: End-of-shift summaries are automatically compiled and delivered to management dashboards."
  ],
  "flow": "[Floor Terminals / Barcode Scanners]\n             │\n             ▼\n[Next.js / React Frontend Application]\n  ├─ Fast Data Entry Forms with Barcode Listener\n  ├─ QC Tolerance Validation Engine\n  └─ Live Production Dashboard\n             │ (REST / Server Actions)\n             ▼\n[PostgreSQL Database]\n  ├─ Audit Logs & Timestamped Edits\n  └─ Automated PDF / Excel Report Generator",
  "tech": [
   "Next.js",
   "TypeScript",
   "PostgreSQL",
   "Python",
   "Tailwind CSS",
   "Docker"
  ],
  "lesson": "Internal tools succeed or fail based on how well they fit into the physical ergonomics and daily habits of floor operators.",
  "photos": [],
  "video": false,
  "youtube": "",
  "links": []
 },
 {
  "slug": "system-overtime-management",
  "title": "System Overtime Management",
  "role": "Software Engineer",
  "year": "2026",
  "result": "",
  "overview": [
   "Managing overtime across hundreds of manufacturing operators in multiple departments (Assembling, SMD, PCBA, etc.) involved complex variables, including 3-shift rotations, mixed employment statuses (Contract, Magang, Outsourcing, Permanent), and differing workweek policies (5-day vs. 6-day). The previous manual, spreadsheet-based workflow was prone to human error in calculating hours and break times, lacked real-time visibility, and required hours of administrative overhead each day to compile reports and collect physical signatures."
  ],
  "outcome": [
   "90% Reduction in Administrative Overhead: Cut daily overtime reporting and SPKL compilation time from 1–2 hours per day down to under 5 seconds with one-click automated Excel exports.",
   "100% Calculation Accuracy: Eliminated manual entry discrepancies in overtime durations, shift differentials, and break deductions, ensuring payroll compliance and error-free audit trails.",
   "Real-Time Operational Visibility: Enabled plant leaders and management to track overtime trends, departmental rankings, and monthly workload allocations instantly through interactive dashboards.",
   "Paperless & Accelerated Validation: Streamlined on-the-floor operator verification and approval flows, significantly minimizing paper waste and approval bottlenecks."
  ],
  "details": [
   "Developed a responsive, on-premise MVC web platform built with PHP, SQL Server, Tailwind CSS, and Vanilla JavaScript, optimized for air-gapped intranet environments. Key automations include a Rule-Based Schedule Engine that instantly computes start/end times and mandatory break deductions based on work patterns; a Dual-Tier Approval Workflow powered by 3-second background AJAX polling for real-time status updates; an Automated Multi-Department Excel Generator (PhpSpreadsheet) that dynamically splits summaries and embeds digital signature images (PNG) per department; and an Integrated Gemini AI Assistant for automated workforce overtime analytics."
  ],
  "flow": "[ 1. SUBMISSION ]\n  Leader/Admin selects Dept, Line, Shift, Date, Hours & Operators\n         │\n         ▼\n  Schedule Engine automatically computes Start/End Times & Break Deductions\n         │\n         ▼\n  Stored into MS SQL Server Database (Status: PENDING)\n[ 2. REAL-TIME VALIDATION & APPROVAL ]\n  Operator verifies attendance (Scan NIK / Digital TTD) ──> Status: Operator Approved\n         │\n         ▼\n  Live UI updates via 3-second AJAX Polling (No page refresh needed)\n         │\n         ▼\n  Admin reviews, adjusts real duration & approves ───────> Status: Admin Approved\n[ 3. REPORTING & EXPORT ]\n  Admin clicks \"Daily Report\" (Single or Multi-Department Filter)\n         │\n         ▼\n  PhpSpreadsheet builds formatted Excel Workbook:\n    ├── Sheet 1: SUMMARY (Line/Shift & Status breakdown separated per Dept)\n    └── Sheet 2-N: Category Sheets\n         │\n         ▼\n  Embeds Digital Signature PNGs from File Server directly into table rows\n         │\n         ▼\n  Instant .xlsx File Download (< 5 seconds)",
  "tech": [
   "Tailwind CSS",
   "SQL Server",
   "PHP"
  ],
  "lesson": "",
  "photos": [
   [
    "system-overtime-management-0.webp",
    "System Overtime Management, picture 1"
   ],
   [
    "system-overtime-management-1.webp",
    "System Overtime Management, picture 2"
   ]
  ],
  "video": false,
  "youtube": "",
  "links": []
 },
 {
  "slug": "cloudio",
  "title": "Cloudio",
  "role": "Software Engineer",
  "year": "2026",
  "result": "",
  "overview": [
   "Cloudio plays music in the browser, on a laptop or a phone. Pick a song or a mood, and it builds the queue and follows along with the lyrics.",
   "The song titles, artists, covers and lyrics in these screenshots and the video are samples."
  ],
  "outcome": [],
  "details": [
   "Mood picks: choose a mood or type your own, and get a queue of up to 20 songs.",
   "Synced lyrics: the current line stands out as the song plays, with a translate button.",
   "Search: songs, artists and albums from one box.",
   "Song detection: find a song with the microphone or a TikTok or Instagram link.",
   "Collection: liked songs, playlists and songs saved for offline.",
   "Phone: full-screen player, and it installs like an app."
  ],
  "flow": "[ Browser ]\n  Next.js + Zustand\n  Player, queue, lyrics\n        │\n        ▼\n[ Next.js API ]\n  Search, moods, lyrics\n        │\n        ▼\n[ Resolver ]\n  FastAPI service\n  Prepares the audio stream",
  "tech": [
   "Python",
   "FastAPI",
   "Next.js",
   "TypeScript",
   "Tailwind CSS"
  ],
  "lesson": "",
  "photos": [
   [
    "cloudio-mood.webp",
    "Home with the Night Drive mood playing"
   ],
   [
    "cloudio-lyrics.webp",
    "Player with synced lyrics"
   ],
   [
    "cloudio-search.webp",
    "Search results for one word"
   ],
   [
    "cloudio-collection.webp",
    "Collection with liked songs"
   ],
   [
    "cloudio-detect.webp",
    "Song detection with the microphone"
   ]
  ],
  "video": true,
  "youtube": "",
  "links": [
   "https://cloudio-music.vercel.app/"
  ]
 },
 {
  "slug": "website-tracking-progres-gym",
  "title": "Website Tracking Progres Gym",
  "role": "Software Engineer",
  "year": "2026",
  "result": "",
  "overview": [
   "A gym progress tracking platform designed to help users manage workouts and monitor their training performance over time.",
   "Users can log exercises, sets, reps, and weights, track workout history, and review their progression through a structured dashboard. The goal of the platform is to replace scattered workout notes with a centralized system that makes training progress easier to measure, understand, and maintain."
  ],
  "outcome": [],
  "details": [],
  "flow": "",
  "tech": [
   "Next.js",
   "TypeScript",
   "Tailwind CSS",
   "Supabase"
  ],
  "lesson": "",
  "photos": [
   [
    "website-tracking-progres-gym-0.webp",
    "Website Tracking Progres Gym, picture 1"
   ],
   [
    "website-tracking-progres-gym-1.webp",
    "Website Tracking Progres Gym, picture 2"
   ],
   [
    "website-tracking-progres-gym-2.webp",
    "Website Tracking Progres Gym, picture 3"
   ]
  ],
  "video": true,
  "youtube": "",
  "links": [
   "https://gym-bro-strong.vercel.app/"
  ]
 },
 {
  "slug": "celengan-genz",
  "title": "Celengan GenZ",
  "role": "Software Engineer",
  "year": "2026",
  "result": "",
  "overview": [
   "A personal finance management platform designed to help users monitor cashflow, manage budgets, track savings goals, and understand their financial health from a single dashboard.",
   "The application provides a complete overview of income, expenses, available balance, and net cashflow, supported by visual reports and spending distribution charts. Users can manage transactions, create savings goals, split bills, allocate emergency funds, organize multiple wallets, and review detailed financial reports.",
   "The goal of the platform is to make personal financial management more structured, transparent, and easier to understand through a modern and data-driven interface."
  ],
  "outcome": [],
  "details": [],
  "flow": "",
  "tech": [
   "Next.js",
   "TypeScript",
   "Tailwind CSS",
   "Supabase"
  ],
  "lesson": "",
  "photos": [
   [
    "celengan-genz-0.webp",
    "Celengan GenZ, picture 1"
   ],
   [
    "celengan-genz-1.webp",
    "Celengan GenZ, picture 2"
   ],
   [
    "celengan-genz-2.webp",
    "Celengan GenZ, picture 3"
   ]
  ],
  "video": true,
  "youtube": "",
  "links": [
   "https://celengan-gen-z.vercel.app/"
  ]
 },
 {
  "slug": "iot-water-quality",
  "title": "IoT Water Quality Monitoring System",
  "role": "Software Engineer",
  "year": "2024",
  "result": "",
  "overview": [
   "Water quality parameters such as temperature, pH, turbidity, and Total Dissolved Solids (TDS) are typically measured using separate instruments, making continuous monitoring difficult and requiring manual data collection.",
   "I-SANSUS was developed as an IoT-based water quality monitoring system that continuously collects multiple water parameters using sensors connected to an ESP32. The device sends monitoring data to a custom backend through HTTP, where the readings are processed and stored in MongoDB.",
   "A Flutter mobile application provides users with a centralized dashboard to monitor current water conditions, view individual parameters, and understand the overall water quality status remotely."
  ],
  "outcome": [
   "Combined four water quality parameters into a single IoT monitoring system.",
   "Eliminated the need to manually check each water parameter using separate monitoring devices.",
   "Enabled remote access to water quality data through a Flutter mobile application.",
   "Centralized current and historical sensor readings in MongoDB for easier monitoring and analysis.",
   "Provided users with a simplified water quality status based on multiple sensor measurements.",
   "Created an end-to-end IoT architecture covering sensor acquisition, ESP32 communication, backend processing, database storage, and mobile visualization."
  ],
  "details": [
   "Multi-Sensor IoT Monitoring: Integrated temperature, pH, turbidity, and TDS sensors into a single ESP32-based monitoring device.",
   "ESP32 Edge Device: Handles sensor acquisition, data formatting, and Wi-Fi communication before transmitting readings to the backend.",
   "Custom HTTP Communication: Designed a lightweight HTTP/JSON communication layer between the ESP32 and backend without relying on third-party IoT platforms.",
   "Custom Backend API: Built dedicated REST API endpoints for receiving sensor readings, retrieving monitoring data, and serving the mobile application.",
   "MongoDB Data Storage: Stores sensor readings, device information, and historical monitoring data in a flexible document-based database.",
   "Flutter Mobile Application: Developed a cross-platform mobile dashboard for monitoring water parameters and overall water condition.",
   "Water Quality Evaluation: Processes multiple sensor parameters to provide a simplified water condition status for the user.",
   "Remote Monitoring: Allows users to monitor water conditions remotely without directly accessing the physical sensor device."
  ],
  "flow": "I-SANSUS IoT Monitoring Architecture\n[Water Container / Water Source]\n                │\n                ▼\n      [Sensor Layer]\n   ├─ Temperature Sensor\n   ├─ pH Sensor\n   ├─ Turbidity Sensor\n   └─ TDS Sensor\n                │\n                ▼\n        [ESP32 Device]\n   ├─ Sensor acquisition\n   ├─ Value calibration\n   ├─ Local data formatting\n   └─ HTTP communication\n                │\n                │ POST /api/monitoring\n                ▼\n       [Backend Service]\n   ├─ HTTP API Endpoint\n   ├─ Authentication / Device Validation\n   ├─ Monitoring Data Processing\n   ├─ Threshold Rule Evaluation\n   ├─ Water Condition Classification\n   └─ Data Access Layer\n                │\n                ▼\n           [MongoDB]\n   ├─ monitoring_readings\n   ├─ devices\n   ├─ alerts / status\n   └─ historical_logs\n                │\n                ▲\n                │ GET /api/latest\n                │ GET /api/history\n                │ GET /api/status\n                ▼\n      [Flutter Mobile Application]\n   ├─ Realtime Monitoring Dashboard\n   ├─ Parameter Detail Screen\n   ├─ Water Quality Status View\n   └─ Historical Monitoring Visualization",
  "tech": [
   "Flutter",
   "MongoDB",
   "Node.js",
   "ESP32 & Microcontrollers"
  ],
  "lesson": "",
  "photos": [
   [
    "iot-water-quality-0.webp",
    "IoT Water Quality Monitoring System, picture 1"
   ]
  ],
  "video": false,
  "youtube": "",
  "links": []
 },
 {
  "slug": "iot-plant-disease-monitoring-detection",
  "title": "IoT Tomato Plant Disease Monitoring & Early Detection",
  "role": "Lead Engineer (Thesis)",
  "year": "2024",
  "result": "92.8% classification accuracy across 5 major tomato leaf conditions",
  "overview": [
   "The system combines an IoT environmental monitoring station with a mobile deep learning computer vision model to diagnose plant diseases before visible crop failure occurs."
  ],
  "outcome": [
   "Demonstrated the practical convergence of embedded electronics, IoT connectivity, and applied machine learning in precision agriculture."
  ],
  "details": [
   "Autonomous Sensing: Node wakes every 15 minutes, samples 4 sensors, transmits JSON payload, and enters 15μA deep sleep.",
   "Predictive Alarm: Backend calculates VPD (Vapor Pressure Deficit) and alerts farmer when conditions are optimal for fungal spore germination."
  ],
  "flow": "[Greenhouse Sensor Array] (DHT22, Soil Moisture, LDR)\n             │\n             ▼\n[ESP32 Edge Microcontroller]\n             │ (HTTP)\n             ▼\n[Cloud Backend & Database]\n             │\n             ▼\n[Android Mobile Application]\n  ├─ Real-Time Sensor Telemetry\n  ├─ On-Device TFLite Leaf Disease Classifier\n  └─ Microclimate Risk Warning System",
  "tech": [
   "ESP32 & Microcontrollers",
   "Industrial Electrical Wiring & Safety",
   "Python",
   "Computer Vision (OpenCV, YOLO)",
   "Flutter"
  ],
  "lesson": "Edge AI and low-power firmware design require rigorous optimization of memory footprints and compute cycles.",
  "photos": [
   [
    "iot-plant-disease-monitoring-detection-0.webp",
    "IoT Tomato Plant Disease Monitoring & Early Detection, picture 1"
   ],
   [
    "iot-plant-disease-monitoring-detection-1.webp",
    "IoT Tomato Plant Disease Monitoring & Early Detection, picture 2"
   ]
  ],
  "video": false,
  "youtube": "nOs9Bi024Tg",
  "links": [
   "https://github.com/asepirfans/tomato_app"
  ]
 },
 {
  "slug": "cloud-microservices-scalable-rest-api",
  "title": "Cloud Microservices & Scalable REST API Architecture",
  "role": "Cloud & Backend Engineer",
  "year": "2023",
  "result": "Handled simulated 5,000 requests/min with <180ms p95 response time",
  "overview": [
   "The system needed to support both application backend workloads and machine learning inference while remaining scalable, secure, and easy to deploy.",
   "Combining the ML model and backend into a single service would create dependency conflicts, increase deployment complexity, and prevent each workload from scaling independently.",
   "I designed a cloud-native architecture on Google Cloud Platform that separates the ML inference API and Node.js backend into independent Cloud Run services, each with its own CI/CD pipeline. The system integrates Cloud SQL, Cloud Storage, Secret Manager, and Serverless VPC connectivity to support secure and production-ready application workloads."
  ],
  "outcome": [
   "Reduced application deployment to approximately 3 minutes through automated GitHub → Cloud Build → Cloud Run CI/CD.",
   "Achieved fully independent deployments for the backend API and ML inference service.",
   "Eliminated manual container build and server deployment steps through automated cloud-native delivery.",
   "Enabled automatic workload scaling through Google Cloud Run without provisioning dedicated application servers.",
   "Improved production security through centralized secret management and private Cloud SQL connectivity."
  ],
  "details": [
   "Independent Service Architecture: Separated the Node.js backend and machine learning inference service into independent Cloud Run deployments, allowing each workload to scale, update, and fail independently.",
   "Automated CI/CD Pipeline: GitHub pushes automatically trigger Google Cloud Build to build container images, publish them to Container Registry, and deploy new revisions to Cloud Run.",
   "Containerized Deployment: Packaged both backend and ML services as Docker containers to ensure consistent environments across development and production.",
   "Serverless Compute: Used Google Cloud Run to provide auto-scaling, managed infrastructure, and on-demand execution without maintaining dedicated application servers.",
   "Dedicated ML Inference API: Exposed the machine learning model as an independent HTTP API, keeping ML-specific dependencies isolated from the main application backend.",
   "Secure Secret Management: Stored database credentials, API keys, and environment secrets using Google Cloud Secret Manager instead of embedding sensitive values in source code.",
   "Private Database Connectivity: Connected Cloud Run to Cloud SQL through a Serverless VPC Connector to provide controlled access to application data.",
   "Object Storage Integration: Used Google Cloud Storage for application files and assets that should not be stored directly inside the relational database.",
   "Mobile-to-Cloud API Integration: Designed the backend as the primary API layer for the mobile client while coordinating database, storage, and machine learning inference requests.",
   "Independent Deployment Lifecycle: Backend changes and ML model changes can be released independently, reducing deployment risk and avoiding unnecessary full-system redeployment."
  ],
  "flow": "                         CLOUD-NATIVE ML SYSTEM\n ┌──────────────────── CI/CD — ML SERVICE ──────────────────────┐\n [ML Engineer]\n       │\n       ▼\n [Google Colab]\n Model Training\n       │\n       ▼\n    [GitHub]\n       │\n       ▼\n [Cloud Build]\n       │\n       ▼\n [Container Registry]\n       │\n       ▼\n [Cloud Run]\n   ML API\n       ▲\n       │ REST / HTTP\n       │\n ──────┼─────────────────────────────────────────────────────────\n       │\n       │\n [Backend API]\n [Cloud Run]\n       │\n       ├────────► [ML API]\n       │          Model Inference\n       │\n       ├────────► [Cloud Storage]\n       │          Object / File Storage\n       │\n       ├────────► [Secret Manager]\n       │          Credentials / Secrets\n       │\n       ▼\n [Serverless VPC Connector]\n       │\n       ▼\n    [Cloud SQL]\n Application Database\n       ▲\n       │\n       │ HTTPS / REST\n       │\n [Mobile Client]\n ┌────────────── CI/CD — BACKEND SERVICE ───────────────────────┐\n [Backend Developer]\n       │\n       ▼\n    [GitHub]\n       │\n       ▼\n [Cloud Build]\n       │\n       ▼\n [Container Registry]\n       │\n       ▼\n [Cloud Run Backend API]",
  "tech": [
   "FastAPI",
   "Node.js",
   "Google Cloud Run",
   "Docker",
   "GitHub Actions CI/CD",
   "Python",
   "MySQL"
  ],
  "lesson": "Cloud-native architectures require deliberate connection management and container size optimization to succeed under serverless autoscaling.",
  "photos": [
   [
    "cloud-microservices-scalable-rest-api-0.webp",
    "Cloud Microservices & Scalable REST API Architecture, picture 1"
   ]
  ],
  "video": false,
  "youtube": "",
  "links": [
   "https://github.com/smart-rinse/api-smartrinse"
  ]
 },
 {
  "slug": "qc-inspection-system",
  "title": "QC Inspection System",
  "role": "Software Engineer",
  "year": "2026",
  "result": "",
  "overview": [
   "Every lot is inspected before it ships. This app moves that work from paper to the browser: inspectors scan each unit, fill in a checklist and send it for approval.",
   "The screens and video here are a redesigned demo with sample data. The system used at work is internal."
  ],
  "outcome": [],
  "details": [
   "Scan check: the code on the box is compared with the code on the product.",
   "Digital checklist: a lot can only be sent when every item is checked.",
   "Two-step approval: one person checks, another approves, and either can return the lot.",
   "History: every step is recorded with a name and time.",
   "Reports: approved lots can be exported to Excel."
  ],
  "flow": "[ Inspector ]\n  Scan box + product\n  Fill in the checklist\n        │\n        ▼\n[ Checker ]\n  Check, or return it\n        │\n        ▼\n[ Approver ]\n  Approve, or return it\n        │\n        ▼\n[ Done ]\n  Excel report, print, PDF",
  "tech": [
   "SQL Server",
   "PHP"
  ],
  "lesson": "",
  "photos": [
   [
    "qc-inspection-system-demo-scan.webp",
    "Scan screen: box and product codes match"
   ],
   [
    "qc-inspection-system-demo-checklist.webp",
    "Checklist with seven of ten items checked"
   ],
   [
    "qc-inspection-system-demo-approvals.webp",
    "Board with inspected, checked and approved lots"
   ],
   [
    "qc-inspection-system-demo-report.webp",
    "Report of an approved lot"
   ]
  ],
  "video": true,
  "youtube": "",
  "links": []
 }
]
export const JOBS = [
 {
  "period": "Oct 2024 – Present",
  "role": "Automation & Software Engineer",
  "company": "PT Samjin Indonesia",
  "location": "Bekasi / Cikarang, Indonesia",
  "points": [
   "Built and deployed an OCR-based LCD inspection system for remote control screens, dropping defect escapes from several weekly to 0–1.",
   "Engineered deep learning computer vision model (YOLOv8) to automatically identify and classify NG (defective) products inline.",
   "Developed custom internal factory digitalization systems from scratch (incoming goods QC, production tracking, overtime logs), eliminating physical paper workflows.",
   "Implemented industrial IoT data pipelines streaming machine telemetry from PLCs and ESP32 microcontrollers into real-time monitoring interfaces via Modbus protocol.",
   "Programmed and optimized Mitsubishi, Omron, and LS Master PLCs, reducing required operators per production area from 3 to 1–2.",
   "Key Achievement: Awarded Best Employee 2025 (Digitalization & Automation category) out of 300+ company-wide employees."
  ]
 },
 {
  "period": "Aug 2024 – Sep 2024",
  "role": "Automation & Backend Engineer (Freelance)",
  "company": "PT Samudra Teknologi Pertiwi",
  "location": "Bandung, Indonesia",
  "points": [
   "Designed and built an Autonomous Mobile Archive Cabinet System integrating electromechanical robotics with software control.",
   "Implemented bidirectional Modbus communication between PLC and Raspberry Pi for real-time motion control, localization, and safety telemetry.",
   "Developed RESTful APIs and backend services using Python (Flask) and PostgreSQL to manage cabinet coordinate grids and retrieval commands.",
   "Conducted electrical safety wiring, signal troubleshooting, and compliance checks for stable field deployment."
  ]
 },
 {
  "period": "Feb 2023 – Jul 2023",
  "role": "Cloud Computing Cohort (Distinction Graduate)",
  "company": "Bangkit Academy (Google, Tokopedia, Gojek & Traveloka)",
  "location": "Remote, Indonesia",
  "points": [
   "Engineered scalable RESTful microservices for the capstone project using FastAPI (Python) and Node.js.",
   "Configured and deployed automated CI/CD pipelines via GitHub Actions into Google Cloud Run containers.",
   "Awarded Distinction Graduate (top-tier) and ranked in the Top 50 Final Capstone Projects nationwide."
  ]
 }
]
export const SKILLS = {
 "Software & AI": [
  "Python",
  "TypeScript",
  "Next.js",
  "Node.js",
  "FastAPI",
  "Flask",
  "Tailwind CSS",
  "Computer Vision (OpenCV, YOLO)",
  "OCR (Optical Character Recognition)",
  "Tkinter (Desktop GUI)"
 ],
 "Automation & Hardware": [
  "PLC (Mitsubishi, Omron, Siemens, LS)",
  "CX-Programmer & GX-Works",
  "Modbus Protocol (RTU/TCP)",
  "ESP32 & Microcontrollers",
  "Raspberry Pi",
  "Industrial Electrical Wiring & Safety"
 ],
 "Databases & Cloud": [
  "PostgreSQL",
  "MySQL",
  "SQL Server",
  "MongoDB",
  "Supabase",
  "Google Cloud Run",
  "Docker",
  "GitHub Actions CI/CD"
 ],
 "Languages & Frameworks": [
  "Flutter",
  "PHP"
 ]
}
