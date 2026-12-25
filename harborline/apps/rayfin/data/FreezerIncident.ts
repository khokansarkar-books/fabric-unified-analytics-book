// rayfin/data/FreezerIncident.ts
import { entity, uuid, text, int } from '@microsoft/rayfin-core';

@entity()
export class FreezerIncident {
  @uuid() id!: string;
  @int() storeId!: number;
  @text() freezerKey!: string;           // for example "37-1"
  @text() actionTaken!: string;          // moved stock, called maintenance...
  @text({ optional: true }) notes?: string;
  @int() unitsDiscarded!: number;
}
