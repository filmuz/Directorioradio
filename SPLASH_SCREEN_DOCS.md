# Splash Screen Implementation for Directorio Tuxpan

## Overview
This document describes the implementation of a branded splash screen for the Directorio Tuxpan Expo app, following Expo guidelines and best practices.

## Implementation Details

### 1. Dependencies
- `expo-splash-screen`: Native splash screen API for Expo/React Native
- `expo-status-bar`: Status bar management

### 2. Configuration in app.json
The splash screen is configured in `app.json` with the following settings:

```json
"splash": {
  "image": "./assets/splash-icon.png",
  "resizeMode": "contain",
  "backgroundColor": "#2E7D32"
}
```

### 3. Branding Assets

#### Logo Design
- **Primary Color**: #2E7D32 (Dark Green)
- **Secondary Color**: #4CAF50 (Light Green) 
- **Accent Color**: #FFFFFF (White)
- **Design Elements**: Location pin icon representing Tuxpan as a destination

#### Asset Specifications
- **Splash Icon**: 1242x2436px (iPhone splash screen size)
- **App Icon**: 1024x1024px (recommended by Expo)
- **Format**: PNG with transparency support
- **Background**: Solid color matching the theme

### 4. Implementation Features

#### JavaScript/TypeScript Code
The splash screen implementation includes:

1. **Prevent Auto Hide**: `SplashScreen.preventAutoHideAsync()` keeps the native splash visible
2. **Loading State**: Custom loading screen while app initializes
3. **Asset Preloading**: Placeholder for fonts, API calls, and other assets
4. **Automatic Hide**: `SplashScreen.hideAsync()` called when app is ready
5. **Layout Callback**: Ensures splash hides after layout measurement

#### Key Components
- **Loading Simulation**: 3-second delay to demonstrate splash screen
- **Branded Interface**: Custom splash screen with logo and branding
- **Responsive Design**: Centered layout that works on all device sizes
- **Error Handling**: Try-catch block for robust loading process

### 5. Expo Preload Discovery

For managed workflow users, the splash screen automatically handles asset discovery:

- Asset files in `assets/` directory are automatically preloaded
- `@expo/preload` handles resource management
- Custom splash image is discovered from `app.json` configuration

### 6. Usage Instructions

#### Running the App
```bash
npm start
# or
npm run android
# or  
npm run ios
# or
npm run web
```

#### Development Workflow
1. The splash screen will appear immediately when the app launches
2. It will remain visible for 3 seconds while "loading"
3. The custom splash screen will be replaced by the main app content
4. Test on different devices to ensure proper display

### 7. Customization Options

#### Background Color
Change the `backgroundColor` in `app.json` and corresponding CSS:
- Current: `#2E7D32` (Dark Green)
- Alternative options: `#1B5E20`, `#388E3C`, `#4CAF50`

#### Loading Duration
Modify the timeout in `App.tsx`:
```javascript
await new Promise(resolve => setTimeout(resolve, 3000)); // Change 3000 to desired milliseconds
```

#### Branding Text
Update the splash screen text in `App.tsx`:
- Title: "Directorio Tuxpan"
- Subtitle: "Tu directorio local"

### 8. Production Considerations

#### Asset Optimization
- Use optimized PNG files for smaller bundle sizes
- Consider SVG assets where applicable
- Implement progressive image loading for better performance

#### Loading Performance
- Replace the artificial delay with actual app initialization logic
- Preload critical fonts and resources
- Implement proper error boundaries

#### Platform-Specific Assets
- iOS: Follow Apple Human Interface Guidelines
- Android: Consider Material Design principles
- Web: Ensure proper responsive behavior

### 9. Testing Checklist

- [ ] Splash screen appears immediately on app launch
- [ ] Branding is clearly visible and professional
- [ ] Loading time is appropriate (not too fast/slow)
- [ ] App content appears smoothly after loading
- [ ] No flash or jumping during transition
- [ ] Works across different device sizes and orientations
- [ ] Performance is acceptable on lower-end devices

### 10. Troubleshooting

#### Common Issues
1. **Splash screen doesn't appear**: Check `app.json` configuration and asset paths
2. **App crashes on launch**: Verify all imports and dependencies
3. **Performance issues**: Optimize asset sizes and loading logic
4. **Platform differences**: Test on target platforms separately

#### Debug Tools
- Use Expo Developer Tools for debugging
- Check console logs for loading errors
- Monitor performance with React Native Debugger

## Files Modified
- `App.tsx`: Main app component with splash screen logic
- `app.json`: Expo configuration with splash screen settings
- `assets/splash-icon.png`: Custom branded splash screen image
- `package.json`: Added `expo-splash-screen` dependency

## Next Steps
1. Replace loading simulation with actual app initialization
2. Add custom fonts for improved branding
3. Implement responsive splash screen for different device sizes
4. Add platform-specific optimizations
5. Implement analytics to track app launch performance