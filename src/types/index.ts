/**
 * Common types and interfaces for the Directorio Tuxpan app
 */

export interface ApiResponse<T = unknown> {
  success: boolean;
  data?: T;
  error?: string;
}

export interface NavigationParams {
  [key: string]: unknown;
}
