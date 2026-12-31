import * as Location from 'expo-location';
import { requestLocationPermission, checkPermissionsStatus } from '../src/utils/permissions';

// Mock dependencies explicitly to ensure control
jest.mock('expo-location', () => ({
    requestForegroundPermissionsAsync: jest.fn(),
    getForegroundPermissionsAsync: jest.fn(),
}));

jest.mock('expo-image-picker', () => ({
    requestCameraPermissionsAsync: jest.fn(),
    getCameraPermissionsAsync: jest.fn(() => Promise.resolve({ status: 'granted' })),
}));

jest.mock('expo-notifications', () => ({
    getPermissionsAsync: jest.fn(() => Promise.resolve({ status: 'granted' })),
    requestPermissionsAsync: jest.fn(() => Promise.resolve({ status: 'granted' })),
}));

describe('Permissions Utils', () => {
    beforeEach(() => {
        jest.clearAllMocks();
        (Location.getForegroundPermissionsAsync as jest.Mock).mockResolvedValue({ status: 'granted' });
        (Location.requestForegroundPermissionsAsync as jest.Mock).mockResolvedValue({ status: 'granted' });
    });

    it('should result true if location granted', async () => {
        const result = await requestLocationPermission();
        expect(result).toBe(true);
    });

    it('should result false if location denied', async () => {
        (Location.requestForegroundPermissionsAsync as jest.Mock).mockResolvedValue({ status: 'denied' });
        const result = await requestLocationPermission();
        expect(result).toBe(false);
    });

    it('should report denied location independently of camera and notifications', async () => {
        (Location.getForegroundPermissionsAsync as jest.Mock).mockResolvedValue({ status: 'denied' });
        expect(await checkPermissionsStatus()).toEqual({ location: false, camera: true, notifications: true });
    });

    it('should check status correctly', async () => {
        const status = await checkPermissionsStatus();
        expect(status).toEqual(expect.objectContaining({
            location: true,
            notifications: true,
            camera: true
        }));
    });
});
