import Foundation

/// Digino Custom Self-Hosted MTProto Server Configuration for macOS
/// Update `customHost`, `customPort`, and `rsaPublicKeyPem` via `digino-server.config.json`
public enum DiginoServerConfig {
    public static let brandName = "Digino"
    public static let useCustomServer = true
    public static let customHost = "mtproto.digino.app"
    public static let customPort: Int32 = 443
    public static let customTestPort: Int32 = 10443
    public static let primaryDcId: Int32 = 2
    public static let webApiBaseUrl = "https://digino.app/api"
    public static let themeVoidHex: UInt32 = 0x07070D
    public static let themeSurfaceHex: UInt32 = 0x0E101C
    public static let themeAccentBlueHex: UInt32 = 0x4B6BFF
    public static let themeAccentVioletHex: UInt32 = 0x7C3AED
}
