package net.aetherium.texturas3d;

import net.minecraft.util.Identifier;
import software.bernie.geckolib.model.DefaultedEntityGeoModel;

public final class JadeWhisperfoxModel extends DefaultedEntityGeoModel<JadeWhisperfoxAnimatable> {
    public JadeWhisperfoxModel() {
        super(Identifier.of(AetheriumTexturas3DClient.MOD_ID, "jade_whisperfox"));
    }
}
