# Directorio Tuxpan Mobile App

A React Native mobile application built with Expo and TypeScript.

## Features

- **Expo Framework**: Easy development and deployment with Expo
- **TypeScript**: Full type safety across the codebase
- **React Native Reanimated**: Smooth animations and transitions
- **Gesture Handler**: Advanced gesture handling capabilities
- **Audio Playback**: Built-in audio support via expo-av
- **Linear Gradient UI**: Modern gradient-based UI components

## Project Structure

```
directorio-tuxpan/
├── src/
│   ├── components/       # Reusable UI components
│   ├── screens/          # Screen components
│   └── theme/            # Theme configuration and constants
├── App.tsx               # Root application component
├── app.config.ts         # Expo configuration
├── tsconfig.json         # TypeScript configuration
├── babel.config.js       # Babel configuration (Reanimated)
├── package.json          # Dependencies and scripts
└── README.md             # This file
```

## Installation

1. Install dependencies:
   ```bash
   npm install
   # or
   yarn install
   ```

2. Start the development server:
   ```bash
   npm start
   # or
   yarn start
   ```

## Development

### Running on Different Platforms

- **iOS**: `npm run ios` (requires macOS with Xcode)
- **Android**: `npm run android` (requires Android Studio or Android SDK)
- **Web**: `npm run web`
- **All Platforms**: `npm start` (opens Expo CLI for manual selection)

### Building the Project

For production builds, use the Expo application or Expo CLI:

```bash
eas build
```

For local builds:

```bash
expo build:android
expo build:ios
```

## Dependencies

### Core Dependencies
- **expo**: Development platform and runtime
- **react**: UI library
- **react-native**: Native components and APIs

### Features
- **expo-av**: Audio and video playback
- **expo-linear-gradient**: Gradient UI components
- **react-native-reanimated**: Advanced animation library
- **react-native-gesture-handler**: Gesture recognition
- **react-native-screens**: Performance optimization

### Development
- **TypeScript**: Type-safe development
- **Babel**: JavaScript transpiling with Reanimated plugin
- **ESLint**: Code quality and style checking

## Configuration

### Reanimated Setup

The project is configured to use React Native Reanimated v3 with the required Babel plugin. This enables:
- Worklets for running code on the UI thread
- Advanced animation capabilities
- Gesture-driven animations

### Theme Configuration

Edit `src/theme/index.ts` to customize:
- Color scheme
- Spacing and layout
- Typography
- Border radius values

## Best Practices

1. **Components**: Keep components focused and reusable
2. **TypeScript**: Use strict type checking
3. **Navigation**: Use React Navigation for screen navigation (to be added)
4. **State Management**: Consider Redux or Context API for state (to be added)
5. **Testing**: Write unit and integration tests

## Troubleshooting

### Reanimated Issues
If you encounter Reanimated errors:
1. Clear node_modules: `rm -rf node_modules && npm install`
2. Reset Expo: `expo doctor --fix-dependencies`
3. Clear Babel cache: `expo start --clear`

### Port Already in Use
If the default Expo port is in use:
```bash
expo start --tunnel
# or specify a different port
expo start --port 19001
```

## License

Proprietary

## Contributing

Follow the coding standards and TypeScript conventions established in the project.
