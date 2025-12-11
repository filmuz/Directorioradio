# Directorio Tuxpan

A directory app for Tuxpan, built with Expo and React Native.

## Features

- **Branded Splash Screen**: Custom-designed splash screen with "Directorio Tuxpan" branding
- **Cross-Platform**: Works on iOS, Android, and Web
- **TypeScript**: Full TypeScript support for better development experience
- **Modern Architecture**: Built with Expo's latest architecture

## Quick Start

### Prerequisites
- Node.js 18+ 
- npm or yarn
- Expo CLI (installed automatically)

### Installation

1. Clone and navigate to the project:
```bash
cd DirectorioTuxpan
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

4. Run on specific platforms:
```bash
# Android
npm run android

# iOS (requires macOS)
npm run ios

# Web
npm run web
```

## Project Structure

```
DirectorioTuxpan/
├── assets/                 # Static assets (images, fonts, etc.)
│   ├── splash-icon.png    # Branded splash screen image
│   ├── icon.png           # App icon
│   └── logo.svg           # Vector logo
├── App.tsx                # Main application component
├── app.json              # Expo configuration
├── package.json          # Dependencies and scripts
└── SPLASH_SCREEN_DOCS.md # Detailed splash screen documentation
```

## Splash Screen Implementation

The app features a custom-branded splash screen that:

- Prevents auto-hide to ensure brand visibility
- Displays "Directorio Tuxpan" branding with location pin icon
- Uses a green color scheme (#2E7D32) matching the app theme
- Automatically hides when the app is ready

### Configuration

Splash screen is configured in `app.json`:

```json
{
  "expo": {
    "splash": {
      "image": "./assets/splash-icon.png",
      "resizeMode": "contain",
      "backgroundColor": "#2E7D32"
    }
  }
}
```

See [SPLASH_SCREEN_DOCS.md](./SPLASH_SCREEN_DOCS.md) for detailed implementation information.

## Dependencies

### Core Dependencies
- `expo`: ~54.0.27 - Expo framework
- `react`: 19.1.0 - React library
- `react-native`: 0.81.5 - React Native framework
- `expo-status-bar`: ~3.0.9 - Status bar management

### Splash Screen
- `expo-splash-screen`: ^31.0.12 - Native splash screen API

### Development Dependencies  
- `typescript`: ~5.9.2 - TypeScript support
- `@types/react`: ~19.1.0 - React type definitions

## Development

### Code Style
- TypeScript for type safety
- Functional components with hooks
- StyleSheet for styling (no external styling libraries)

### Testing
- Use Expo's built-in testing tools
- Test on physical devices for best results
- Check different screen sizes and orientations

## Building for Production

### Development Build
```bash
eas build --platform android
eas build --platform ios
```

### Submit to App Stores
```bash
eas submit --platform android
eas submit --platform ios
```

## Configuration

### App Settings
Edit `app.json` to customize:
- App name and metadata
- Splash screen settings
- Platform-specific configurations
- Icon and branding assets

### Environment Variables
For production builds, configure environment variables through EAS:
- API endpoints
- Feature flags
- Analytics keys

## Troubleshooting

### Common Issues

1. **Metro bundler issues**: Run `npm start -- --clear`
2. **iOS simulator problems**: Reset simulator and try again
3. **Android emulator issues**: Invalidate caches and restart
4. **Splash screen not showing**: Verify asset paths in `app.json`

### Debug Tools
- Expo Developer Tools
- React Native Debugger
- Chrome DevTools (for web)

## Contributing

1. Follow existing code patterns and style
2. Test on multiple platforms
3. Update documentation for new features
4. Use TypeScript for all new code

## License

Private project - all rights reserved.

## Support

For issues related to:
- **Expo**: Check [Expo Documentation](https://docs.expo.dev)
- **React Native**: See [React Native Docs](https://reactnative.dev)
- **Project-specific**: Contact the development team