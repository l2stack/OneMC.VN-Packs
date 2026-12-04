#version 330

#moj_import <minecraft:fog.glsl>
#moj_import <minecraft:dynamictransforms.glsl>

uniform sampler2D Sampler0;

in float sphericalVertexDistance;
in float cylindricalVertexDistance;
in vec4 vertexColor;
in vec2 texCoord0;

out vec4 fragColor;

in float shineOn;
in float shineT;
in vec2 shineRel;

void main() {
    vec4 color = texture(Sampler0, texCoord0) * vertexColor * ColorModulator;
    if (color.a < 0.1) {
        discard;
    }
    if (shineOn > 0.5 && shineT >= 0.0) {
        float shineD = shineRel.x * 0.85 + shineRel.y * 0.15;
        float shineX = shineD - (shineT * 1.6 - 0.3);
        float shineK = clamp(exp(-shineX * shineX / 0.0098) + 0.55 * exp(-(shineX + 0.16) * (shineX + 0.16) / 0.0008), 0.0, 1.0);
        color.rgb = mix(color.rgb, vec3(1.0, 0.96, 0.82), shineK * 0.75) + shineK * 0.18;
    }
    fragColor = apply_fog(color, sphericalVertexDistance, cylindricalVertexDistance, FogEnvironmentalStart, FogEnvironmentalEnd, FogRenderDistanceStart, FogRenderDistanceEnd, FogColor);
}
