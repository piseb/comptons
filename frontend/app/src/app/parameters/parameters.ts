import { Component } from '@angular/core';
import { MatTabsModule } from '@angular/material/tabs';
import { Accounts } from '../accounts/accounts';

@Component({
  selector: 'app-parameters',
  imports: [Accounts, MatTabsModule],
  templateUrl: './parameters.html',
  styleUrl: './parameters.css',
})
export class Parameters {}
