#version 330

#if !defined(IS_GUI) && !defined(IS_SEE_THROUGH)
#moj_import <minecraft:fog.glsl>
#endif

#moj_import <minecraft:dynamictransforms.glsl>

uniform sampler2D Sampler0;

#if !defined(IS_GUI) && !defined(IS_SEE_THROUGH)
in float sphericalVertexDistance;
in float cylindricalVertexDistance;
#endif

in vec4 vertexColor;
in vec2 texCoord0;

out vec4 fragColor;

in float shineOn;
in float shineT;
in vec2 shineRel;

void main() {
#ifdef IS_GRAYSCALE
    vec4 texColor = texture(Sampler0, texCoord0).rrrr;
#else
    vec4 texColor = texture(Sampler0, texCoord0);
#endif

#ifdef IS_SEE_THROUGH
    vec4 color = texColor * vertexColor;
#else
    vec4 color = texColor * vertexColor * ColorModulator;
#endif
    if (color.a < 0.1) {
        discard;
    }
    if (shineOn > 0.5 && shineT >= 0.0) {
        float shineD = shineRel.x * 0.85 + shineRel.y * 0.15;
        float shineX = shineD - (shineT * 1.6 - 0.3);
        float shineK = clamp(exp(-shineX * shineX / 0.0098) + 0.55 * exp(-(shineX + 0.16) * (shineX + 0.16) / 0.0008), 0.0, 1.0);
        color.rgb = mix(color.rgb, vec3(1.0, 0.96, 0.82), shineK * 0.75) + shineK * 0.18;
    }

#ifdef IS_SEE_THROUGH
    fragColor = color * ColorModulator;
#elif defined(IS_GUI)
    fragColor = color;
#else
    fragColor = apply_fog(color, sphericalVertexDistance, cylindricalVertexDistance, FogEnvironmentalStart, FogEnvironmentalEnd, FogRenderDistanceStart, FogRenderDistanceEnd, FogColor);
#endif
}
