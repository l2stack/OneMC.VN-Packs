#version 330
#extension GL_ARB_separate_shader_objects : require

#include <minecraft:light.glsl>
#include <minecraft:fog.glsl>
#include <minecraft:dynamictransforms.glsl>
#include <minecraft:projection.glsl>
#include <minecraft:sample_lightmap.glsl>
#include <minecraft:globals.glsl>

layout(location = 0) in vec3 Position;
layout(location = 1) in vec4 Color;
layout(location = 2) in vec2 UV0;
layout(location = 3) in ivec2 UV1;
layout(location = 4) in ivec2 UV2;
#ifdef GLINT_SPECIAL
layout(location = 5) in vec2 UV3;
#endif
layout(location = 6) in vec3 Normal;

#ifndef OIT_ALPHA_ONLY
uniform sampler2D Sampler1;
uniform sampler2D Sampler2;

layout(location = 0) out float sphericalVertexDistance;
layout(location = 1) out float cylindricalVertexDistance;
#endif
layout(location = 2) out vec4 vertexColor;
#ifndef OIT_ALPHA_ONLY
layout(location = 3) out vec4 lightMapColor;
layout(location = 4) out vec4 overlayColor;
#endif

layout(location = 5) out vec2 texCoord0;
#ifdef GLINT
layout(location = 6) out vec2 texCoordGlint;
#endif

// Biến đổi phần dịch chuyển sang hệ trục của ô túi đồ.
vec3 guiShardOffset(vec3 offset, bool bucket) {
    vec3 angles = radians(bucket ? vec3(28.0, 35.0, 0.0) : vec3(12.0, -19.0, -34.0));
    vec3 s = sin(angles), c = cos(angles);
    offset.xy = mat2(c.z, s.z, -s.z, c.z) * offset.xy;
    offset.xz = mat2(c.y, -s.y, s.y, c.y) * offset.xz;
    offset.yz = mat2(c.x, s.x, -s.x, c.x) * offset.yz;
    return offset * vec3(1.0, -1.0, 1.0) * (bucket ? 0.78 : 0.59);
}

void main() {
    vec3 position = Position;
    vec4 sourceColor = Color;
    ivec3 tag = ivec3(round(Color.rgb * 255.0));
    ivec2 encoded = tag.gb - ivec2(128);
    if ((tag.r == 249 || tag.r == 250) && Color.a == 1.0
        && abs(encoded.x) <= 96 && abs(encoded.y) <= 24
        && any(notEqual(encoded, ivec2(0)))) {
        vec2 radial = vec2(encoded) / 8.0;
        float phase = 6.28318530718 * fract(GameTime * 1000.0);
        float turn = 0.19 * sin(phase);
        float drift = 1.0 + 0.065 * (1.0 - cos(phase));
        vec2 slid = drift * mat2(cos(turn), sin(turn), -sin(turn), cos(turn)) * radial - radial;
        float bob = 0.62 * dot(normalize(radial), vec2(sin(phase), cos(phase)));
        vec3 offset = vec3(slid.x, bob, slid.y);

        // Các đỉnh vật phẩm đã qua pose trên CPU. Dùng hướng GUI đã biết.
        position += abs(ProjMat[3][3] - 1.0) < 0.001
            ? guiShardOffset(offset, tag.r == 250)
            : offset / 16.0;
        sourceColor.rgb = vec3(1.0);
    }
    gl_Position = ProjMat * ModelViewMat * vec4(position, 1.0);

    #ifndef OIT_ALPHA_ONLY
    sphericalVertexDistance = fog_spherical_distance(position);
    cylindricalVertexDistance = fog_cylindrical_distance(position);
    #endif
    vertexColor = minecraft_mix_light(Light0_Direction, Light1_Direction, Normal, sourceColor);
    #ifndef OIT_ALPHA_ONLY
    lightMapColor = sample_lightmap(Sampler2, UV2);
    overlayColor = texelFetch(Sampler1, UV1, 0);
    #endif

    texCoord0 = UV0;
    #ifdef GLINT
    #ifdef GLINT_SPECIAL
    texCoordGlint = (TextureMat * vec4(UV3, 0.0, 1.0)).xy;
    #else
    texCoordGlint = (TextureMat * vec4(UV0, 0.0, 1.0)).xy;
    #endif
    #endif
}
