// node pack_actors.mjs in.glb out.glb : like pack.mjs, but leaves skinned and morphing meshes on their own node
import {NodeIO} from '@gltf-transform/core';import {ALL_EXTENSIONS} from '@gltf-transform/extensions';import {weld,meshopt,prune,dedup,resample} from '@gltf-transform/functions';import {MeshoptEncoder} from 'meshoptimizer'
await MeshoptEncoder.ready;const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.encoder':MeshoptEncoder})
const [,,i,o]=process.argv,d=await io.read(i);for(const n of d.getRoot().listNodes()){const m=n.getMesh();if(m&&!n.getSkin()&&!m.listPrimitives()[0].listTargets().length)n.setMesh(null).addChild(d.createNode().setMesh(m))}
await d.transform(resample(),weld(),dedup({propertyTypes:['Accessor','Material']}),prune({keepAttributes:true}),meshopt({encoder:MeshoptEncoder,level:'medium',quantizePosition:14}));await io.write(o,d)
for(const a of d.getRoot().listAnimations())console.log(a.getName(),a.listChannels().length,'channels',Math.max(...a.listSamplers().map(s=>s.getInput().getMax([])[0])).toFixed(2)+'s')
