// Chay trong Blockbench (mo tinhlinh_01_v6.bbmodel): ghi tu the tung frame ra frames.json
(() => {
  const FPS = 8, ONCE = /^(spawn|despawn|.*_to_.*)$/
  const groups = {}; Group.all.forEach(g => groups[g.name] = g)
  const els = [...Cube.all, ...Mesh.all]
  const r = v => Math.round(v * 1000) / 1000
  const V = () => new THREE.Vector3(), Q = () => new THREE.Quaternion()
  Timeline.pause(); Modes.options.animate.select()
  const out = { uuids: els.map(e => e.uuid), bones: els.map(e => e.parent.name), anims: [] }
  let rest
  for (const a of Animation.all) {
    a.select()
    const once = ONCE.test(a.name)
    const n = a.name === 'fly' ? 10 : Math.max(4, Math.round(a.length * FPS) + (once ? 1 : 0))
    const frames = []
    for (let i = 0; i < n; i++) {
      Timeline.setTime(once ? a.length * i / (n - 1) : a.length * i / n)
      Animator.showDefaultPose(true)
      const root = groups.root.mesh
      rest = rest || { p: root.position.clone(), q: root.quaternion.clone() }
      Animator.preview()
      root.position.copy(rest.p)
      if (a.name.includes('orbit')) root.quaternion.copy(rest.q)
      Project.model_3d.updateMatrixWorld(true)
      frames.push(els.map(e => {
        const m = e.mesh; m.geometry.computeBoundingBox()
        const b = m.geometry.boundingBox
        const c = m.localToWorld(b.getCenter(V())), s = b.getSize(V()).multiply(m.getWorldScale(V()))
        const bone = e.parent.mesh
        const p = bone.getWorldPosition(V()), bq = bone.getWorldQuaternion(Q()), eq = m.getWorldQuaternion(Q())
        return [c.x, c.y, c.z, s.x, s.y, s.z, eq.x, eq.y, eq.z, eq.w, p.x, p.y, p.z, bq.x, bq.y, bq.z, bq.w].map(r)
      }))
    }
    out.anims.push({ name: a.name, length: a.length, loop: !once, frames })
  }
  Animator.showDefaultPose()
  Blockbench.writeFile('D:\\Data\\workspace\\OneMC.VN-Packs\\source\\tinhlinh\\frames.json', { content: JSON.stringify(out) })
  return out.anims.map(a => a.name + ':' + a.frames.length).join(' ')
})()
