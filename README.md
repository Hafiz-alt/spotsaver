<div align="center">

# 🚗 SpotSaver

### Find Your Car. Beat the Clock.

*Never forget where you parked again*

[![Expo](https://img.shields.io/badge/Expo-SDK%2054-000020?style=for-the-badge&logo=expo&logoColor=white)](https://expo.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.9-3178C6?style=for-the-badge&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![React Native](https://img.shields.io/badge/React%20Native-0.81-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://reactnative.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

[📱 Download APK](https://expo.dev/artifacts/eas/gmqXyZeuFE7VSBcZr46o11.apk) • [🐛 Report Bug](https://github.com/Hafiz-alt/spotsaver/issues) • [✨ Request Feature](https://github.com/Hafiz-alt/spotsaver/issues)

</div>

---

## 🎯 The Problem

We've all been there:
- 🏢 **Lost in massive parking lots** - "Was it Level 3 or Level 4?"
- ⏰ **Parking meter anxiety** - Rushing back before the time expires
- 🚙 **Multiple vehicles** - "Which car did I take today?"
- 📸 **Forgetting landmarks** - "Was it near the red pillar or the elevator?"

**SpotSaver solves this.** One tap to save your spot, photo, and notes. Set a timer. Find your way back. Simple.

---

## ✨ Features

### 🎯 Core Features
- **📍 One-Tap Save** - Save your parking location with GPS coordinates
- **📸 Photo Capture** - Attach photos of your parking spot or surroundings
- **📝 Smart Notes** - Add custom notes like "Basement B2, Near Lift"
- **⏱️ Parking Timers** - Set countdown timers with notifications
- **🗺️ Navigate Back** - Get directions to your saved spot
- **📜 History** - View all your past parking locations

### 🚗 Vehicle Management
- **Multi-Vehicle Support** - Track parking for multiple cars
- **Vehicle Photos** - Add photos and plate numbers for easy identification
- **Active Vehicle** - Auto-tag parking spots with your current vehicle

### 🤖 Smart Features
- **Auto-Detect Parking** - Optional motion-based parking detection
- **Distance Tracking** - Real-time distance to your parked car
- **Local-first storage** - Saved spot history and vehicle records stay on-device; GPS and external directions depend on device capabilities and map service availability

### 🔒 Privacy First
- **Local Storage** - Parking records stay on your device unless you explicitly open external directions
- **No app-integrated analytics** - The app does not include an analytics service
- **No Account Required** - No sign-up, no cloud sync

---

## 📱 Screenshots

Existing device screenshots of the home and timer screens. The app's local web export can also be reviewed without an account; camera and sensor-dependent features need a compatible mobile device.

<div align="center">

| Home screen | Parking timer |
|:-----------:|:-------------:|
| <img src="./assets/home.png" alt="SpotSaver home screen" width="270" /> | <img src="./assets/timer.png" alt="Parking timer screen" width="270" /> |

</div>

The following are real screenshots from the locally exported web app, with synthetic parking notes, coordinates and vehicle records.

| Parking history | Saved spot | Vehicles |
|---|---|---|
| <img src="./assets/history.png" alt="Parking history with synthetic records" width="250" /> | <img src="./assets/save.png" alt="Saved spot with synthetic coordinates" width="250" /> | <img src="./assets/vehicle.png" alt="Vehicle screen with fictional registration" width="250" /> |

To reproduce the browser smoke test and these screenshots, run `npx expo export -p web`, install Python Playwright (`python -m pip install playwright`; `python -m playwright install chromium`), then run `python scripts/smoke_web.py`. Add `--capture` to save the synthetic screenshots. This script serves the local web export, seeds a fresh browser with test-only records and blocks external requests.

For any new captures, avoid personal parking data.

---

## 🛠️ Tech Stack

### Frontend
- **React Native** - Cross-platform mobile framework
- **Expo SDK 54** - Development platform and tooling
- **TypeScript** - Type-safe development
- **React Navigation** - Native navigation

### Core Libraries
- **expo-location** - GPS and geolocation
- **expo-camera** - Photo capture
- **expo-notifications** - Local notifications
- **@react-native-async-storage/async-storage** - Local data persistence
- **expo-haptics** - Tactile feedback

### Development
- **Jest** - Unit testing
- **TypeScript** - Static type checking

---

## 🏗️ Architecture Highlights

### Modular Service Layer
```
src/
├── services/
│   ├── storage.ts       # AsyncStorage abstraction
│   ├── camera.ts        # Image capture & compression
│   ├── autoSave.ts      # Smart parking detection
│   └── notifications.ts # Timer notifications
├── models/
│   ├── Spot.ts          # Parking spot type
│   └── Vehicle.ts       # Vehicle type
└── screens/
    ├── HomeScreen.tsx
    ├── SavedSpotScreen.tsx
    └── VehicleScreen.tsx
```

### Key Design Decisions
- **Type-Safe Models** - Full TypeScript coverage
- **Storage Migrations** - Schema versioning for data integrity
- **Error Boundaries** - Graceful error handling
- **Performance Optimized** - Image compression, batched storage operations
- **Local-first** - No account or server required for storing records; external directions may need internet

---

## 🔒 Privacy & Permissions

SpotSaver is designed with **privacy as a priority**:

| Permission | Purpose | When Used |
|------------|---------|-----------|
| 📍 **Location** | Save coordinates and calculate distance | When saving and while viewing distance information |
| 📸 **Camera** | Attach photos to spots | Only when you take a photo |
| 🔔 **Notifications** | Parking timer alerts | Only when timer is active |

**Parking records are stored locally on your device.** If you open an external maps app, the destination coordinates are passed to that service.

See [PRIVACY_POLICY.md](./PRIVACY_POLICY.md) for full details.

---

## 🚀 Getting Started

### Prerequisites
- Node.js 20.19.4 or newer (Node 22/24 recommended) and npm
- Expo CLI via `npx expo`
- For Android: Android Studio or physical device
- For iOS: Xcode (macOS only) or physical device

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Hafiz-alt/spotsaver.git
   cd spotsaver
   ```

2. **Install dependencies**
   ```bash
   npm ci
   ```

3. **Start the development server**
   ```bash
   npx expo start
   ```

4. **Run on device/emulator**
   - Press `a` for Android emulator
   - Press `i` for iOS simulator (macOS only)
   - Scan QR code with a compatible Expo Go app/dev build on your phone for native feature checks

### Building for Production

**Android APK:**
```bash
eas build --platform android --profile preview
```

**Production Build:**
```bash
eas build --platform android --profile production
```

See [EAS Build documentation](https://docs.expo.dev/build/introduction/) for more details.

---

## 🧪 Testing

From a clean checkout:

```bash
npm ci
npm test -- --runInBand
npx tsc --noEmit
npx expo export -p web
```

**Verified December 31, 2026:** Node v24.24.0, npm 11.21.3, Linux. All 8 Jest suites passed (20 tests); the TypeScript check and web export also completed successfully. The unit tests use dependency mocks and cover parking history, camera/compression fallback, permissions, notification scheduling, map links, auto-save and utilities. They do not measure device latency or replace testing real hardware. The local browser smoke check also passed: History → Saved Spot, verified synthetic coordinates and notes, and Vehicles showing a fictional registration.

### Device smoke checks

On a compatible development build, grant permissions, save a synthetic parking location and note, confirm it appears first in History, open the saved spot, and check the timer reminder. Add a fictional vehicle and verify it becomes active. Exercise a denied permission and ensure the app remains usable. Use an emulator or test phone and avoid real plate or location data in screenshots. Browser tests cannot prove native camera, motion sensor, GPS accuracy or notification delivery behavior.

---

## 🗺️ Roadmap

### ✅ Completed
- [x] Core parking spot save/retrieve
- [x] Photo capture and compression
- [x] Multi-vehicle support
- [x] Parking timers with notifications
- [x] Smart auto-detect parking
- [x] Image compression (800px width and quality 0.5) and batched history writes

### 🚧 In Progress
- [ ] Map view with saved spots
- [ ] Export parking history
- [ ] Dark mode support

### 💡 Future Ideas
- [ ] Share parking location with friends
- [ ] Parking lot occupancy tracking
- [ ] Integration with parking payment apps
- [ ] Apple Watch companion app
- [ ] Widget support

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](./LICENSE) file for details.

---

## 👨‍💻 Author

**Hafiz**
- MCA Student | Mobile App Developer
- Building real-world solutions for everyday problems
- 📧 Email: hafizmdph88172@gmail.com
- 💼 GitHub: [@Hafiz-alt](https://github.com/Hafiz-alt)

---

<div align="center">

### ⭐ Star this repo if you find it helpful!

**Made with ❤️ for everyone who's ever lost their car in a parking lot**

</div>
