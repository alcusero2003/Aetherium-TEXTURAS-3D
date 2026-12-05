package net.aetherium.texturas3d;

import net.fabricmc.api.ClientModInitializer;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/** Optional client-side visual layer. The server remains authoritative for gameplay. */
public final class AetheriumTexturas3DClient implements ClientModInitializer {
    public static final String MOD_ID = "aetherium_texturas_3d";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

    @Override
    public void onInitializeClient() {
        LOGGER.info("AETHERIUM Texturas 3D client initialized. Visual entity registrations will load from the asset catalog.");
    }
}
